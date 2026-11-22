"""d1347 (DESIGN 11.347): ONE JOB OF THE GATE, WITH THE LIFE'S ORGANISM KEPT (the Gate's code runs unchanged).
usage: gate_turn.py NAME CONFIG_JSON PART SEED OUT_DIR [PER_CUE EVAL_REPS]
  NAME         the configuration's name (it names the result file, as in run_experiments.py)
  CONFIG_JSON  a file holding the organism's configuration, one JSON object
  PART         life or controls
The job is the one run_experiments.py makes for this (configuration, part, seed), and run_experiments.run_job runs it
in this process: the same record under the same file name. One thing is added. gate.routing is wrapped so that the
organism a life hands to it at its end is remembered; after the result file is written that organism is pickled to
<result file>.final.pkl, for the pacemaker's report and the turn's report (pm_report.py, turn_report.py). The wrapper
returns what gate.routing returns and touches nothing. G-C1 of 11.347 checks that this is passive and that the code
at its defaults is the code that made the stored lives: the pacemaker's Gate lives and controls of 11.267, made again
through this file, must be the stored records field for field."""
import json
import os
import pickle
import sys

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

HERE = os.path.dirname(os.path.abspath(__file__))
EXPERIMENTS = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(HERE))))
sys.path.insert(0, EXPERIMENTS)

from lm_core.organism import gate  # noqa: E402
from lm_core.organism import run_experiments as rx  # noqa: E402


def main(argv):
    name, config_path, part, seed, out = argv[:5]
    per_cue = int(argv[5]) if len(argv) > 5 else gate.PER_CUE
    eval_reps = int(argv[6]) if len(argv) > 6 else gate.EVAL_REPS
    if part not in ("life", "controls"):
        raise SystemExit(f"part must be life or controls (got {part!r})")
    with open(config_path) as f:
        config = json.load(f)
    os.makedirs(out, exist_ok=True)
    job = {"name": name, "config": config, "part": part, "cues": 0, "seed": int(seed), "per_cue": per_cue,
           "eval_reps": eval_reps, "out": out}
    path = os.path.join(out, rx.result_name(job))
    if os.path.exists(path):
        raise SystemExit(f"{path} exists: not run again")
    kept = []
    routing = gate.routing

    def remembering(org):
        kept.append(org)
        return routing(org)

    gate.routing = remembering
    try:
        file_name, seconds = rx.run_job(job)
    finally:
        gate.routing = routing
    print(f"done {file_name} ({seconds}s)", flush=True)
    if part == "life":
        if len(kept) != 1:
            raise SystemExit(f"the life handed {len(kept)} organisms to gate.routing; one was expected")
        with open(path + ".final.pkl.tmp", "wb") as f:
            pickle.dump(kept[0], f)
        os.replace(path + ".final.pkl.tmp", path + ".final.pkl")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
