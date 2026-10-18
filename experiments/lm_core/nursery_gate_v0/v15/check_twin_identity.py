#!/usr/bin/env python3
"""d129: check that a notebook twin TRAINED exactly as its physics learner (same seeds), so the suite scores are a paired
comparison of the two read paths on identical learner states. Compares only fields set by training, never by answers.

argv: PHYS_TAG[,PHYS_TAG2] PHYS_CLASS TWIN_TAG TWIN_CLASS [suite ...]"""
import json, os, sys  # noqa: E401
DEV = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "v09", "artifacts", "v014_dev")
SEEDS = tuple(int(x) for x in os.environ.get("SCORE_SEEDS", "101,102,103,104").split(","))
TRAIN_FIELDS = {
    "capacity": ("n_committed", "n_carved", "owners", "archive_len", "released", "refused_evict", "recycled",
                 "release_refused", "n_consolidated"),
    "similar14": ("splits_made", "split_routes", "superseded", "counters", "id_checks", "sep_checks"),
    "bandit": ("learner_counters", "cons_checks", "id_checks", "authority", ("revision", "train_success_curve")),
    "composed": (),
    "pressure": ("maint_released", "maint_consolidated", "nomaint_released", "nomaint_consolidated"),
}
NB_KEYS = ("nb_calls", "nb_agree", "nb_fallback")
# read-side counters (set by answers, not by training) are never compared; a counter missing from an older record is 0
READ_KEYS = NB_KEYS + ("pr_calls", "pr_agree", "di_calls", "di_agree", "di_store", "di_novel", "di_hop", "pc_extra",
                       "pc_missing")


def load(tags, cls, suite, seed):
    for t in tags:
        p = os.path.join(DEV, t, f"{cls}_{suite}_{seed}.json")
        if os.path.exists(p):
            return json.load(open(p))["result"]
    return None


def get(d, f):
    if isinstance(f, tuple):
        for k in f:
            d = d.get(k) if isinstance(d, dict) else None
        return d
    v = d.get(f)
    if isinstance(v, dict):
        v = {k: x for k, x in v.items() if k not in READ_KEYS and x != 0}
    return v


def main():
    ptags, pcls, ttag, tcls = sys.argv[1].split(","), sys.argv[2], sys.argv[3], sys.argv[4]
    suites = sys.argv[5:] or list(TRAIN_FIELDS)
    for s in suites:
        for seed in SEEDS:
            a, b = load(ptags, pcls, s, seed), load([ttag], tcls, s, seed)
            if a is None or b is None:
                print(f"{s} {seed}: missing ({'phys' if a is None else 'twin'})")
                continue
            bad = [f if isinstance(f, str) else ".".join(f) for f in TRAIN_FIELDS[s] if get(a, f) != get(b, f)]
            fields = [f if isinstance(f, str) else ".".join(f) for f in TRAIN_FIELDS[s]]
            print(f"{s} {seed}: {'IDENTICAL' if not bad else 'DIFFERS ' + str(bad)} ({len(fields)} training fields)")


if __name__ == "__main__":
    main()
