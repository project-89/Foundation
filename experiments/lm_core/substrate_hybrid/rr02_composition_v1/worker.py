"""One model load and one closed query batch; no evaluator import or feedback."""
import json
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from experiments.lm_core.substrate_hybrid.rr02_composition_v1.model import Composer
from experiments.lm_core.substrate_hybrid.rr02_composition_v1.protocol import validate


def main():
    if len(sys.argv) != 2:
        raise ValueError("one pinned local model directory required")
    raw = sys.stdin.buffer.read(16385)
    if len(raw) > 16384:
        raise ValueError("oversized query payload")
    batch = json.loads(raw)
    if type(batch) is not list or len(batch) != 72:
        raise ValueError("exactly 72 queries required")
    for query in batch:
        validate(query)
    started = time.monotonic()
    model = Composer(sys.argv[1])
    model.assert_frozen()
    rows = [model.compose(query) for query in batch]
    model.assert_frozen()
    print(json.dumps({"rows": rows, "parameters_before": model.before,
                      "parameters_after": model.parameter_digest(),
                      "elapsed_seconds": time.monotonic() - started},
                     sort_keys=True, allow_nan=False), flush=True)


if __name__ == "__main__":
    main()
