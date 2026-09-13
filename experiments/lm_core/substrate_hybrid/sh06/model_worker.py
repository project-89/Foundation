"""Frozen model worker: receives public cues and actual memory suggestions only.

No evaluator import, task map, seed, arm/lineage identity, transcript, feedback,
dynamic prompt, arbitrary path message, persistent score cache or online update.
Cooperative process separation is not an adversarial-OS sandbox certificate.
"""
import argparse
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from experiments.lm_core.substrate_hybrid.sh06.adapter import FrozenTransformer
from experiments.lm_core.substrate_hybrid.sh06 import wire


def serve(model, incoming, outgoing):
    wire.send(outgoing, {"kind": "ready", "parameters_sha256": model.before})
    while True:
        message = wire.receive(incoming, 16384)
        if message.get("kind") == "close":
            wire.fields(message, {"kind"})
            model.assert_frozen()
            wire.send(outgoing, {"kind": "closed", "parameters_sha256": model.parameter_digest()})
            return
        wire.fields(message, {"kind", "queries"})
        if message["kind"] != "infer":
            raise ValueError("undeclared model operation")
        started = time.monotonic()
        results = model.decide_batch(message["queries"])
        wire.send(outgoing, {"kind": "inference", "results": results,
                             "seconds": time.monotonic() - started,
                             "parameters_sha256": model.before})


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model-dir", required=True)
    args = parser.parse_args()
    model = FrozenTransformer(args.model_dir)
    serve(model, sys.stdin.buffer, sys.stdout.buffer)


if __name__ == "__main__":
    main()
