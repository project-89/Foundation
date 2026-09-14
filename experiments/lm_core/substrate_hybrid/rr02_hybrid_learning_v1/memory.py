"""Epoch-enforced RR01 learner port; no task table, evaluator, RNG or model.

Read-only epochs 0/2/3 explicitly extend the older 4/13 public read port. The
sampler, classifier, acquisition and revision primitives remain unchanged.
"""
from dataclasses import asdict
import math

from experiments.lm_core.substrate_hybrid.reliable_readout_v1 import mechanism as M
from experiments.lm_core.substrate_hybrid.sh06 import wire

KINDS = ("treatment", "reset", "no_learning", "scramble", "lookup", "recurrent",
         "attention", "context_only", "oracle_facts", "unchanged_world_twin")


class Attention(M.Learner):
    def __init__(self, checkpoint=None):
        super().__init__("lookup")
        self.attention_calls = self.dot_products = 0
        self.last_attention = None
        if checkpoint is not None:
            if type(checkpoint) is not bytes or len(checkpoint) != 1:
                raise ValueError("one-byte attention checkpoint required")
            value = checkpoint[0]
            codes = (value & 3, (value >> 2) & 3)
            if value >= 16 or 3 in codes:
                raise ValueError("noncanonical attention checkpoint")
            self.state = M.R.Runtime(tuple((0, -1, 1)[c] for c in codes))
            self.boundary = 3

    def _read(self, sample, tape, *, gate):
        M.R.checked_tape(tape, M.TAPE_BYTES)
        cell = M.R.sense(sample)
        occupied = [i for i, value in enumerate(self.state.memory) if value != 0]
        self.attention_calls += 1
        logits, weights = [], []
        total = 0.0
        if cell is not None and occupied:
            query = (int(cell == 0), int(cell == 1))
            keys = ((1, 0), (0, 1))
            logits = [float(4 * sum(q * k for q, k in zip(query, keys[i]))) for i in occupied]
            self.dot_products += len(occupied)
            exponentials = [math.exp(x - max(logits)) for x in logits]
            weights = [x / sum(exponentials) for x in exponentials]
            total = sum(w * self.state.memory[i] for w, i in zip(weights, occupied))
        action = None if cell is None or not occupied or total == 0 else total > 0
        self.last_attention = dict(cell=cell, occupied=occupied, logits=logits,
                                   weights=weights, weighted_value=total)
        return M.Readout(action, None, 0, "softmax_associative")

    def checkpoint(self):
        super().checkpoint()  # exact inherited live/epoch/busy guards, then close
        codes = {0: 0, -1: 1, 1: 2}
        return bytes([codes[self.state.memory[0]] | (codes[self.state.memory[1]] << 2)])


class EmptyMemory(M.Learner):
    def __init__(self, checkpoint=None):
        super().__init__("lookup")
        if checkpoint is not None:
            if type(checkpoint) is not bytes or checkpoint != b"":
                raise ValueError("empty current-memory checkpoint required")
            self.boundary = 3

    def _baseline_observe(self, cell, observed):
        pass  # observation opportunity consumed; no retained relation state

    def _read(self, sample, tape, *, gate):
        M.R.checked_tape(tape, M.TAPE_BYTES)
        M.R.sense(sample)
        return M.Readout(None, None, 0, "no_persistent_memory")

    def checkpoint(self):
        super().checkpoint()
        return b""


class Memory:
    def __init__(self, kind, checkpoint=None):
        if type(kind) is not str or kind not in KINDS:
            raise ValueError("unknown closed memory kind")
        self.kind = kind
        if kind == "attention":
            self.learner = Attention(checkpoint)
        elif kind in {"context_only", "oracle_facts"}:
            self.learner = EmptyMemory(checkpoint)
        else:
            native = "treatment" if kind in {"scramble", "unchanged_world_twin"} else kind
            self.learner = M.Learner(native, checkpoint)
        self.terminal = False

    def snapshot(self):
        result = self.learner.snapshot()
        if self.kind == "attention":
            result.update(attention_calls=self.learner.attention_calls,
                          dot_products=self.learner.dot_products)
        return result

    @staticmethod
    def words(value, size):
        if type(value) is not str or len(value) != 2 * size:
            raise ValueError("tape encoding size")
        raw = bytes.fromhex(value)
        if raw.hex() != value:
            raise ValueError("noncanonical tape encoding")
        return M.R.checked_tape(raw, size)

    def message(self, value):
        if self.terminal or type(value) is not dict:
            raise ValueError("closed or malformed memory port")
        kind = value.get("kind")
        fields = {"read": {"kind", "sample", "words"},
                  "query": {"kind", "sample", "words"},
                  "acquire": {"kind", "sample", "observed", "words"},
                  "observe": {"kind", "observed"}, "advance": {"kind", "words"},
                  "checkpoint": {"kind"}, "close": {"kind"}}
        if kind not in fields:
            raise ValueError("unknown memory operation")
        wire.fields(value, fields[kind])
        learner = self.learner
        learner._live()
        before = learner.state
        readout, checkpoint = None, None
        if kind in {"read", "query"}:
            words = self.words(value["words"], M.TAPE_BYTES)
            if kind == "read":
                if learner.pending is not None or learner.boundary not in {0, 2, 3, 4, 13}:
                    raise ValueError("read outside explicit read-only epoch")
                readout = learner._read(value["sample"], words, gate=False)
                if learner.state != before or learner.pending is not None:
                    raise ValueError("scored read changed memory/control")
            else:
                readout = learner.query(value["sample"], words)
        elif kind == "acquire":
            learner.acquire(value["sample"], value["observed"],
                            self.words(value["words"], M.R.TRAIN_BYTES))
        elif kind == "observe":
            learner.observe(value["observed"])
        elif kind == "advance":
            learner.advance(self.words(value["words"], M.R.TRAIN_BYTES))
        elif kind == "checkpoint":
            checkpoint = learner.checkpoint().hex()
            self.terminal = True
        else:
            learner.close()
            self.terminal = True
        result = dict(kind=kind, readout=None if readout is None else asdict(readout),
                      checkpoint=checkpoint, snapshot=self.snapshot())
        if self.kind == "attention" and kind in {"read", "query"}:
            result["attention"] = learner.last_attention
        return result
