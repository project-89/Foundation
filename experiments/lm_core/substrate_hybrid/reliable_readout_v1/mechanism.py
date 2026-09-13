"""RR-01 sampled readout/controller candidate; no evaluator, RNG or transformer.

The production decision aggregates inherited six-step endpoint samples. Direct
sign decoding is a separately named diagnostic/baseline, never a fallback.
"""
from dataclasses import asdict, dataclass, replace

from experiments.lm_core.substrate_hybrid.sh06 import runtime as R

SAMPLES = 8192
TAPE_BYTES = SAMPLES * R.READ_BYTES
ARMS = ("original", "read_only", "gate_only", "treatment", "reset",
        "no_learning", "scramble", "lookup", "recurrent", "direct_sign",
        "unchanged_world_twin")


@dataclass(frozen=True)
class Readout:
    decision: bool | None
    positives: int | None
    samples: int
    mode: str


def classify(positives, samples):
    """Strict 63/128-centered band, half-width 1/128. No fitted threshold."""
    R.integer(samples, 1, SAMPLES)
    R.integer(positives, 0, samples)
    if 128 * positives > 64 * samples:
        return True
    if 128 * positives < 62 * samples:
        return False
    return None


def sampled_read(memory, sample, tape, *, aggregate=True):
    memory = R.memory(memory)
    cell = R.sense(sample)
    R.checked_tape(tape, TAPE_BYTES)
    if type(aggregate) is not bool:
        raise ValueError("aggregate flag must be Boolean")
    mode = "aggregate" if aggregate else "single"
    if cell is None:
        return Readout(None, None, 0, mode)
    # R.read(cue=False) returns NOT the endpoint. Sharing the constant cutoff
    # changes no sample, and does not substitute a sign/analytic decision.
    threshold = R.cutoff(-memory[cell])
    samples = SAMPLES if aggregate else 1
    positives = sum(not R.endpoint_at(threshold, tape, i * R.READ_BYTES)
                    for i in range(samples))
    decision = classify(positives, samples) if aggregate else bool(positives)
    return Readout(decision, positives, samples, mode)


def sign_diagnostic(memory, sample, *, historical_recurrent=False):
    memory = R.memory(memory)
    cell = R.sense(sample)
    if cell is None:
        return Readout(None, None, 0, "direct_sign")
    value = memory[cell]
    decision = value > 0 if historical_recurrent or value != 0 else None
    return Readout(decision, None, 0, "direct_sign")


class Learner:
    """Exact acquisition/query/observation/revision epochs with cost counters.

    Only five-byte memory crosses restart. Pending predictions and revision
    permission are transient, and restart is legal only after acquisition A,A.
    """
    def __init__(self, arm, checkpoint=None):
        if arm not in ARMS:
            raise ValueError("unknown arm")
        self.arm = arm
        self.state = R.Runtime() if checkpoint is None else R.restore(checkpoint)
        self.boundary = 0 if checkpoint is None else 3
        self.pending = None
        self.closed = False
        self.observations = self.proposals = self.admitted = self.changes = 0
        self.endpoint_samples = self.saturations = 0
        self.permission = None

    def snapshot(self):
        return {"memory": list(self.state.memory), "boundary": self.boundary,
                "control": asdict(self.state.control), "pending": self.pending,
                "closed": self.closed, "observations": self.observations,
                "proposals": self.proposals, "admitted": self.admitted,
                "changes": self.changes, "endpoint_samples": self.endpoint_samples,
                "saturations": self.saturations, "permission": self.permission}

    def _live(self):
        if self.closed:
            raise ValueError("closed learner")

    def _read(self, sample, tape, *, gate):
        R.checked_tape(tape, TAPE_BYTES)
        if self.arm in {"lookup", "recurrent", "direct_sign"}:
            result = sign_diagnostic(self.state.memory, sample,
                                     historical_recurrent=self.arm == "recurrent")
        else:
            single = self.arm in ({"original", "read_only"} if gate else
                                 {"original", "gate_only"})
            memory = (0, 0) if self.arm == "reset" and not gate else self.state.memory
            result = sampled_read(memory, sample, tape, aggregate=not single)
        self.endpoint_samples += result.samples
        return result

    def read(self, sample, tape):
        self._live()
        if self.pending is not None or self.boundary not in {4, 13}:
            raise ValueError("scored read outside declared boundary")
        return self._read(sample, tape, gate=False)

    def _baseline_observe(self, cell, observed):
        values = list(self.state.memory)
        if self.arm == "lookup":
            values[cell] = R.sign(observed)
        elif self.arm == "recurrent":
            values[cell] = (values[cell] + 16384 * R.sign(observed)) // 2
        else:
            raise ValueError("not an observation-writing baseline")
        self.state = R.Runtime(tuple(values))

    def acquire(self, sample, observed, words):
        self._live()
        R.boolean(observed)
        R.checked_tape(words, R.TRAIN_BYTES)
        cell = {0: 0, 1: 0, 3: 1}.get(self.boundary)
        if cell is None or R.sense(sample) != cell or self.pending is not None:
            raise ValueError("acquisition outside declared epoch")
        before = self.state.memory
        if self.arm in {"lookup", "recurrent"}:
            self._baseline_observe(cell, observed)
        else:
            values, saturated = R.guarded_train(before, cell, False, not observed, words)
            self.proposals += 1
            self.admitted += int(not saturated)
            self.saturations += int(saturated)
            if self.arm != "no_learning":
                self.state = R.Runtime(values)
        self.changes += int(self.state.memory != before)
        self.observations += 1
        self.boundary += 1

    def checkpoint(self):
        self._live()
        if self.boundary != 2 or self.pending is not None or self.state.busy:
            raise ValueError("checkpoint is not current acquisition state")
        result = R.checkpoint(self.state)
        self.closed = True
        return result

    def query(self, sample, tape):
        self._live()
        if self.boundary != 4 or self.pending is not None or R.sense(sample) != 0:
            raise ValueError("extra or misplaced own prediction")
        result = self._read(sample, tape, gate=True)
        self.pending = (0, result.decision)
        return result

    def observe(self, observed):
        self._live()
        R.boolean(observed)
        if self.boundary != 4 or self.pending is None:
            raise ValueError("observation requires an own prediction")
        cell, prediction = self.pending
        before = self.state.memory
        self.permission = prediction is not None and prediction != observed
        if self.arm in {"lookup", "recurrent"}:
            self._baseline_observe(cell, observed)
        elif prediction is not None:
            # Use the inherited gate and eight-tick control once the new reader
            # has supplied its own confident prediction. No target-map access.
            latched = replace(self.state, pending=(cell, prediction))
            self.state = R.observe(latched, observed)
        else:
            self.state = R.Runtime(before)
        self.changes += int(self.state.memory != before)
        self.observations += 1
        self.pending = None
        self.boundary = 5

    def advance(self, words):
        self._live()
        R.checked_tape(words, R.TRAIN_BYTES)
        if not 5 <= self.boundary < 13 or self.pending is not None:
            raise ValueError("revision outside eight fixed slots")
        before = self.state.memory
        if self.arm not in {"lookup", "recurrent"}:
            proposed = self.state.control.permitted and self.state.control.remaining > 0
            after = R.advance(self.state, words)
            self.proposals += int(proposed)
            self.admitted += int(proposed and not after.control.saturation)
            self.saturations += int(proposed and after.control.saturation)
            self.state = replace(after, memory=before) if self.arm == "no_learning" else after
        self.changes += int(self.state.memory != before)
        self.boundary += 1

    def close(self):
        self._live()
        if self.boundary != 13 or self.pending is not None:
            raise ValueError("premature close")
        self.closed = True
