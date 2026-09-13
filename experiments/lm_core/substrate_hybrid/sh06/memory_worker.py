"""Finite epoch-enforced learner/control worker, with no evaluator or model.

Only memory coordinates survive the one checkpoint/worker restart. Phase
enforcement is exact for this closed driver protocol, not arbitrary interleaving
or unforgeable capabilities. All reported labels are received past observations;
no task map, evaluation truth, seed or log is read by this module.
"""
import argparse
from dataclasses import asdict, replace
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from experiments.lm_core.substrate_hybrid.sh06 import runtime as R, port, wire

KINDS = {"substrate", "reset", "no_learning", "context_only", "lookup", "recurrent"}


class Memory:
    def __init__(self, kind, checkpoint=None):
        if kind not in KINDS:
            raise ValueError("unknown memory arm")
        self.kind = kind
        self.state = R.Runtime() if checkpoint is None else R.restore(checkpoint)
        self.boundary = 0 if checkpoint is None else 3
        self.queried = False
        self.proposals = 0
        self.guard_admitted = 0
        self.state_changes = 0
        self.observations = 0

    def snapshot(self):
        return {"memory": list(self.state.memory), "control": asdict(self.state.control),
                "pending": None if self.state.pending is None else list(self.state.pending),
                "boundary": self.boundary, "proposals": self.proposals,
                "guard_admitted": self.guard_admitted,
                "state_changes": self.state_changes, "observations": self.observations}

    def prediction(self, sample, words, *, scored):
        cell = R.sense(sample)
        R.checked_tape(words, R.READ_BYTES)
        if cell is None or self.kind == "context_only":
            return None
        if self.kind == "lookup":
            value = self.state.memory[cell]
            return None if value == 0 else value > 0
        if self.kind == "recurrent":
            return self.state.memory[cell] > 0
        memory = (0, 0) if scored and self.kind == "reset" else self.state.memory
        return R.read(memory, sample, False, words)

    def baseline_observe(self, cell, observed):
        values = list(self.state.memory)
        if self.kind == "lookup":
            values[cell] = 1 if observed else -1
        elif self.kind == "recurrent":
            values[cell] = (values[cell] + 16384 * (1 if observed else -1)) // 2
        self.state = R.Runtime(tuple(values))

    def message(self, message):
        # All ordinary operations reuse the already qualified strict port.
        kind = message.get("kind")
        if kind in {"checkpoint", "close"}:
            wire.fields(message, {"kind"})
            if kind == "checkpoint":
                if self.boundary != 2 or self.state.busy:
                    raise ValueError("checkpoint outside current-memory restart boundary")
                return {"kind": "checkpoint", "bytes": R.checkpoint(self.state).hex(),
                        "snapshot": self.snapshot()}
            if self.boundary != 13:
                raise ValueError("premature memory close")
            return {"kind": "closed", "snapshot": self.snapshot()}
        request = port.parse_request(wire.stable(message))
        kind = request["kind"]
        before = self.state.memory
        prediction = None
        if kind == "read":
            if self.queried:
                raise ValueError("scored read interleaved into pending observation")
            prediction = self.prediction(request["sample"], request["words"], scored=True)
        elif kind == "acquire":
            expected_cell = {0: 0, 1: 0, 3: 1}.get(self.boundary)
            if expected_cell is None or R.sense(request["sample"]) != expected_cell:
                raise ValueError("acquisition outside declared epoch/address")
            if self.kind in {"lookup", "recurrent", "context_only"}:
                self.baseline_observe(expected_cell, request["observed"])
            else:
                self.proposals += 1
                # Same guarded primitive and observation transform as R.acquire;
                # retain its guard result for accounting without a second proposal.
                values, saturated = R.guarded_train(before, expected_cell, False,
                                                    not request["observed"], request["words"])
                self.guard_admitted += int(not saturated)
                next_state = replace(self.state, memory=values)
                self.state = replace(next_state, memory=before) if self.kind == "no_learning" else next_state
            self.observations += 1
            self.boundary += 1
        elif kind == "query":
            if self.boundary != 4 or self.queried or R.sense(request["sample"]) != 0:
                raise ValueError("extra or misplaced detection query")
            self.queried = True
            if self.kind in {"lookup", "recurrent", "context_only"}:
                prediction = self.prediction(request["sample"], request["words"], scored=False)
            else:
                self.state, prediction = R.query(self.state, request["sample"], False, request["words"])
        elif kind == "observe":
            if self.boundary != 4 or not self.queried:
                raise ValueError("observation has no live own-prediction slot")
            if self.kind in {"lookup", "recurrent", "context_only"}:
                self.baseline_observe(0, request["observed"])
            else:
                self.state = R.observe(self.state, request["observed"])
            self.queried = False
            self.observations += 1
            self.boundary = 5
        elif kind == "advance":
            if not 5 <= self.boundary < 13:
                raise ValueError("revision tick outside the eight fixed slots")
            if self.kind not in {"lookup", "recurrent", "context_only"}:
                proposed = self.state.control.permitted and self.state.control.remaining > 0
                self.proposals += int(proposed)
                next_state = R.advance(self.state, request["words"])
                self.guard_admitted += int(proposed and not next_state.control.saturation)
                self.state = replace(next_state, memory=before) if self.kind == "no_learning" else next_state
            self.boundary += 1
        else:
            raise ValueError("unknown memory operation")
        self.state_changes += int(self.state.memory != before)
        return {"kind": kind, "prediction": prediction, "snapshot": self.snapshot()}


def serve(memory, incoming, outgoing):
    wire.send(outgoing, {"kind": "ready", "snapshot": memory.snapshot()})
    while True:
        message = wire.receive(incoming, 2 * R.TRAIN_BYTES + 256)
        started = time.monotonic()
        result = memory.message(message)
        result["seconds"] = time.monotonic() - started
        wire.send(outgoing, result)
        if message["kind"] in {"checkpoint", "close"}:
            return


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--arm-kind", choices=sorted(KINDS), required=True)
    parser.add_argument("--restore-current", action="store_true")
    args = parser.parse_args()
    checkpoint = None
    if args.restore_current:
        message = wire.receive(sys.stdin.buffer, 128)
        wire.fields(message, {"kind", "bytes"})
        if message["kind"] != "restore_current" or type(message["bytes"]) is not str:
            raise ValueError("invalid restore handshake")
        checkpoint = bytes.fromhex(message["bytes"])
        if checkpoint.hex() != message["bytes"]:
            raise ValueError("noncanonical checkpoint")
        R.restore(checkpoint)
    serve(Memory(args.arm_kind, checkpoint), sys.stdin.buffer, sys.stdout.buffer)


if __name__ == "__main__":
    main()
