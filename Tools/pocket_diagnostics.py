"""Descriptive diagnostics from the sealed records. No fitting or new gates."""
import gzip
import json
from pathlib import Path
import sys


def chosen(state, arm, stage):
    return min(state[arm], key=lambda t: t[stage]["clash"]+t[stage]["interaction"])


def changes(observed, arm, variant):
    switched, different, same_start, retained = 0, 0, 0, 0
    by_target = {}
    for pid, bank in observed.items():
        source = chosen(bank["M"], arm, "end")
        tested = chosen(bank[variant], arm, "end")
        forced = next(t for t in bank[variant][arm] if t["start"] == source["start"])
        switched += source["start"] != tested["start"]
        count = 0
        for old, new, fixed in zip(*(t["end"]["phase"] for t in (source, tested, forced)), strict=True):
            different += old != new
            count += old != new
            same_start += old != fixed
            retained += old != new and old != fixed
        by_target[pid] = count
    return dict(switches=switched, changed=different, holding_start=same_start,
                changed_in_both=retained, by_target=by_target)


def overlap(observed, arm):
    """Which original changes does each individual edit reproduce?"""
    out = {}
    for variant in ("L", "A", "O", "T", "B", "local", "pose", "LA"):
        shared, identical, extra = 0, 0, 0
        for bank in observed.values():
            def phases(k):
                return chosen(bank[k], arm, "end")["end"]["phase"]
            for old, full, one in zip(phases("M"), phases("LAO"), phases(variant), strict=True):
                shared += old != full and old != one
                identical += old != full and one == full
                extra += old == full and one != old
        out[variant] = dict(shared=shared, identical_new_angle=identical, extra=extra)
    return out


def gaps(raw, labels):
    """Reference minus mean score at the selected signed states, without any new search."""
    out = {}
    for stage in ("cut", "end"):
        out[stage] = {}
        for pid in ("1vii", "1crn", "1pgb"):
            decoys = [r["variants"]["M"] for r, label in zip(raw["candidates"], labels, strict=True)
                      if label["kind"] == "blind" and label["target"] == pid]
            reference = raw["observed"][pid]["LAO"]
            def parts(s):
                t = chosen(s, "signed", stage)[stage]
                return dict(total=t["score"], common=s["background"]["signed"]+t["clash"],
                            **t["components"])
            base = parts(reference)
            rows = [parts(state) for state in decoys]
            delta = {k: value-sum(t[k] for t in rows)/len(rows) for k, value in base.items()}
            assert abs(sum(x for k, x in delta.items() if k != "total")-delta["total"]) < 1e-8
            for term in ("mismatch", "hydrogen"):
                delta[term+"_omitted_rank"] = 1+sum(t["total"]-t[term] <=
                                                     base["total"]-base[term] for t in rows)
            out[stage][pid] = delta
    return out


def diagnostics(raw):
    observed = raw["observed"]
    shifts = {a: {key: changes(observed, a, key)
                  for key in ("L", "A", "O", "LAO", "pose", "local")}
              for a in ("living", "repulsion")}
    variation = {}
    for name, states in (("measured", [g["M"] for g in observed.values()]),
                         ("rebuilt", [g["LAO"] for g in observed.values()]),
                         ("endpoints", [r["variants"]["M"] for r in raw["candidates"]])):
        # Differences between settled starts can only arise from angular choices.
        spread = {}
        for ch in ("nonpolar", "hydrogen", "opposite", "mismatch", "like"):
            ranges = []
            for state in states:
                terms = [r["end"]["components"][ch] for r in state["signed"]]
                ranges.append(max(terms)-min(terms))
            spread[ch] = dict(nonconstant=sum(x > 1e-8 for x in ranges), maximum=max(ranges))
        variation[name] = spread
    labels = json.loads((Path("docs/audits/centered-contact/panel.json")).read_bytes())["rows"]
    return dict(fixed_start=shifts, signed_variation=variation, gaps=gaps(raw, labels),
                overlap={a: overlap(observed, a) for a in ("living", "repulsion")})


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    with gzip.open(folder/"predictions.json.gz", "rt") as f:
        print(json.dumps(diagnostics(json.load(f)), indent=2, allow_nan=False, sort_keys=True))
