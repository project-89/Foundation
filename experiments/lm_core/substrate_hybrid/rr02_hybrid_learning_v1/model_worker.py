"""Actual fixed Qwen calls. No task tables, memory, evaluator or output cache."""
import argparse
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from experiments.lm_core.substrate_hybrid.sh06 import wire
from experiments.lm_core.substrate_hybrid.rr02_qwen_qualification_v1.model import Model


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model-dir", required=True)
    args = parser.parse_args()
    model = Model(Path(args.model_dir))
    calls = 0
    wire.send(sys.stdout.buffer, dict(kind="ready", parameters=model.before,
        model_id=model.lock["model_id"], revision=model.lock["revision"]))
    while True:
        message = wire.receive(sys.stdin.buffer, 65536)
        if message.get("kind") == "close":
            wire.fields(message, {"kind"})
            model.assert_frozen()
            wire.send(sys.stdout.buffer, dict(kind="closed", parameters=model.before,
                                             calls=calls, forwards=model.counts))
            return
        wire.fields(message, {"kind", "context"})
        if message["kind"] != "infer" or calls >= 1674:
            raise ValueError("model operation/call ceiling")
        started = time.monotonic()
        row = model.inspect(message["context"])
        calls += 1
        wire.send(sys.stdout.buffer, dict(kind="inference", row=row, call=calls,
                                         seconds=time.monotonic() - started))


if __name__ == "__main__":
    main()
