"""Run a snapshot's probe_trace2.py unchanged, and at exit dump every organism's full filing counters (the history
world's JSON keeps only a fixed list, which omits place_foreign/place_partial and the sibling events).
usage: python3 run_probe.py SNAPSHOT_STUDIES_DIR STATS_OUT.json <probe_trace2 arguments...>"""
import atexit
import json
import os
import runpy
import sys

studies, stats_out = os.path.abspath(sys.argv[1]), sys.argv[2]
sys.path.insert(0, os.path.abspath(os.path.join(studies, "../../..")))   # the snapshot's experiments directory
from lm_core.organism import gate  # noqa: E402

orgs = []
_make = gate.make_organism


def make(*a, **k):
    org = _make(*a, **k)
    orgs.append(org)
    return org


gate.make_organism = make


@atexit.register
def dump():
    with open(stats_out, "w") as f:
        json.dump([dict(o.filing.stats) for o in orgs], f)


os.chdir(os.path.join(studies, "d378_long"))
sys.argv = ["probe_trace2.py"] + sys.argv[3:]
runpy.run_path("probe_trace2.py", run_name="__main__")
