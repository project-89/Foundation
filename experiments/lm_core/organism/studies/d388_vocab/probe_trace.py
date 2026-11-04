"""d388 (DESIGN 11.195): d383's probe (training and evaluation with the read-only trace of d378's probe_trace2) on the
vocabulary world: installs history_world_vocab in history_world, then runs d383_curriculum/probe_trace.py unchanged.
Named probe_trace.py so every lane counter sees it. HISTORY_VOCAB sets V (default 16).
usage (from anywhere): python3 -u probe_trace.py SEED DEPTH OUT PER_COMBO EXTRA_JSON STAGES"""
import os
import runpy
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.abspath(os.path.join(HERE, "../../../.."))]
for d in ("d378_long", "d369_history", "d326_context_scale"):
    sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", d)))
import history_world_vocab  # noqa: E402,F401  (installs the vocabulary world in history_world)
runpy.run_path(os.path.join(HERE, "..", "d383_curriculum", "probe_trace.py"), run_name="__main__")
