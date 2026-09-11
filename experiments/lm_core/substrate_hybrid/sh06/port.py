"""Small explicit bridge, without experiment launch or evaluator access."""
import json
from dataclasses import dataclass

try:
    from . import runtime as R
except ImportError:
    import runtime as R


@dataclass(frozen=True)
class Decision:
    action: bool | None
    substrate_prediction: bool | None
    scores: tuple[float, float] | None


def decide(state, sample, words, transformer):
    """Evaluation-only read: does not latch, observe, or modify any memory.

    The transformer receives only the fixed public cue name and the substrate's
    own sampled prediction. A process harness must enforce epoch/feedback policy.
    """
    prediction = R.read(state.memory, sample, False, words)
    cell = R.sense(sample)
    if cell is None:
        return Decision(None, None, None)
    action, scores = transformer.decide(("amber", "violet")[cell], prediction)
    return Decision(action, prediction, scores)


def _object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate request key")
        result[key] = value
    return result


def parse_request(raw):
    """Closed engineering wire grammar; not an OS confinement certificate.

    Deliberately excludes restore, arbitrary memory, supplied predictions,
    permissions, targets, file paths, evaluator identifiers and dynamic prompts.
    """
    if type(raw) is not bytes or len(raw) > 2 * R.TRAIN_BYTES + 256:
        raise ValueError("invalid or oversized request")
    request = json.loads(raw.decode("ascii"), object_pairs_hook=_object)
    if type(request) is not dict:
        raise ValueError("request is not an object")
    kind = request.get("kind")
    fields = {
        "acquire": {"kind", "sample", "observed", "words"},
        "query": {"kind", "sample", "words"},
        "observe": {"kind", "observed"},
        "advance": {"kind", "words"},
        "read": {"kind", "sample", "words"},
    }
    if type(kind) is not str or kind not in fields or set(request) != fields[kind]:
        raise ValueError("unknown operation or noncanonical fields")
    if "sample" in request:
        R.sense(request["sample"])
    if "observed" in request:
        R.boolean(request["observed"])
    if "words" in request:
        expected = R.TRAIN_BYTES if kind in ("acquire", "advance") else R.READ_BYTES
        words = request["words"]
        if type(words) is not str or len(words) != expected * 2:
            raise ValueError("wrong encoded tape length")
        decoded = bytes.fromhex(words)
        if decoded.hex() != words:
            raise ValueError("noncanonical tape encoding")
        request["words"] = R.checked_tape(decoded, expected)
    return request
