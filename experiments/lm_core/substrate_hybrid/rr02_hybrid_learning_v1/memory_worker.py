"""New process restores only canonical current memory, never observation logs."""
import argparse
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from experiments.lm_core.substrate_hybrid.sh06 import wire
from experiments.lm_core.substrate_hybrid.rr02_hybrid_learning_v1.memory import Memory, KINDS


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--kind", choices=KINDS, required=True)
    parser.add_argument("--restore-current", action="store_true")
    args = parser.parse_args()
    checkpoint = None
    if args.restore_current:
        value = wire.receive(sys.stdin.buffer, 128)
        wire.fields(value, {"kind", "bytes"})
        if value["kind"] != "restore_current" or type(value["bytes"]) is not str:
            raise ValueError("invalid current-memory restore handshake")
        checkpoint = bytes.fromhex(value["bytes"])
        if checkpoint.hex() != value["bytes"]:
            raise ValueError("noncanonical checkpoint")
    memory = Memory(args.kind, checkpoint)
    wire.send(sys.stdout.buffer, dict(kind="ready", snapshot=memory.snapshot()))
    while not memory.terminal:
        value = wire.receive(sys.stdin.buffer, 2 * 589824 + 256)
        started = time.monotonic()
        result = memory.message(value)
        result["seconds"] = time.monotonic() - started
        wire.send(sys.stdout.buffer, result)


if __name__ == "__main__":
    main()
