"""One load, immutable public census; completed raw rows survive failure."""
import json
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from experiments.lm_core.substrate_hybrid.rr02_cause_diagnostic_v1.model import DiagnosticModel
from experiments.lm_core.substrate_hybrid.rr02_cause_diagnostic_v1 import protocol as P


def emit(value):
    print(json.dumps(value, sort_keys=True, allow_nan=False), flush=True)


def main():
    if len(sys.argv) != 2:
        raise ValueError("one authenticated local model directory required")
    raw = sys.stdin.buffer.read(65537)
    if len(raw) > 65536:
        raise ValueError("oversized public context batch")
    batch = json.loads(raw)
    if type(batch) is not list or len(batch) != 164:
        raise ValueError("closed context census required")
    for context in batch:
        P.validate(context)
    if batch != P.contexts():
        raise ValueError("context order/census drift")
    started = time.monotonic()
    model = DiagnosticModel(sys.argv[1])
    model.assert_frozen()
    emit({"header": {"parameters_before": model.before, "eos_token_id": model.tokenizer.eos_token_id}})
    for context in batch:
        emit({"row": model.inspect(context)})
    model.assert_frozen()
    emit({"final": {"parameters_after": model.parameter_digest(), "forward_counts": model.counts,
                    "elapsed_seconds": time.monotonic() - started}})


if __name__ == "__main__":
    main()
