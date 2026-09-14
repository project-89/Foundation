"""One inference worker; receives public contexts only and emits every row."""
import json
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from experiments.lm_core.substrate_hybrid.rr02_qwen_qualification_v1.model import Model
from experiments.lm_core.substrate_hybrid.rr02_qwen_qualification_v1 import protocol as P


def emit(value):
    print(json.dumps(value, sort_keys=True, allow_nan=False), flush=True)


def main():
    if len(sys.argv) != 2:
        raise ValueError("one model-directory argument required")
    raw = sys.stdin.buffer.read(65537)
    if len(raw) > 65536:
        raise ValueError("oversized context payload")
    contexts = json.loads(raw)
    if type(contexts) is not list or len(contexts) != 74:
        raise ValueError("context census")
    for context in contexts:
        P.validate(context)
    if contexts != P.contexts():
        raise ValueError("context order/identity")
    started = time.monotonic()
    model = Model(sys.argv[1])
    model.assert_frozen()
    emit({"header": dict(parameters_before=model.before, model_id=model.lock["model_id"], revision=model.lock["revision"])})
    for context in contexts:
        emit({"row": model.inspect(context)})
    model.assert_frozen()
    emit({"final": dict(parameters_after=model.parameter_digest(), forward_counts=model.counts,
                        elapsed_seconds=time.monotonic() - started)})


if __name__ == "__main__":
    main()
