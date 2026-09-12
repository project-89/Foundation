"""Exact, type-sensitive state comparison. No statistical or scientific verdict."""
import json

DEFAULTS = {"probe": False, "boundary": 0, "branch": False, "trial": 0,
            "step": 0, "polynomial": 0, "minusTotal": 16384, "plusTotal": 16384,
            "contrastNumerator": 32768, "proposal": 65536}


def stable(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":"),
                       allow_nan=False, ensure_ascii=False) + "\n").encode()


def compare(expected, actual):
    """Never conflate booleans and integers or silently zip partial corpora."""
    if type(expected) is not list or type(actual) is not list or not expected or len(expected) != len(actual):
        raise ValueError("row count/type differs")
    if len({row["id"] for row in expected}) != len(expected):
        raise ValueError("duplicate expected row")
    for index, (left, right) in enumerate(zip(expected, actual, strict=True)):
        if stable(left) != stable(right):
            raise ValueError(f"translation mismatch at row {index}: {left.get('id')}")


def snapshot(state):
    control = state.control
    return {"memory": list(state.memory),
            "pending": None if state.pending is None else list(state.pending),
            "control": {**DEFAULTS, "decoded": control.decoded,
                        "prediction": control.prediction, "observed": control.observed,
                        "permitted": control.permitted, "remaining": control.remaining,
                        "saturation": control.saturation}}


def execute(runtime, requests, tapes):
    """Call the actual supplied candidate module, never a replacement sampler."""
    state = runtime.Runtime()
    results = []
    for request in requests:
        kind = request["kind"]
        output = None
        if kind == "fresh":
            state = runtime.Runtime(tuple(request["memory"]))
        elif kind == "cutoff":
            output = runtime.cutoff(request["argument"])
        elif kind == "sense":
            output = runtime.sense(request["sample"])
        elif kind == "predict":
            output = runtime.predict(request["argument"], request["cue"], tapes[request["tape"]])
        elif kind == "train":
            from dataclasses import replace
            args = (state.memory, request["cell"], request["cue"],
                    request["observed"], tapes[request["tape"]])
            proposed = runtime.proposal(*args)
            memory, saturated = runtime.guarded_train(*args)
            state = replace(state, memory=memory)
            output = {"proposal": list(proposed), "saturated": saturated}
        elif kind == "acquire":
            state = runtime.acquire(state, request["sample"], request["observed"],
                                    tapes[request["tape"]])
        elif kind == "query":
            state, output = runtime.query(state, request["sample"], request["cue"],
                                          tapes[request["tape"]])
        elif kind == "observe":
            state = runtime.observe(state, request["observed"])
        elif kind == "advance":
            state = runtime.advance(state, tapes[request["tape"]])
        elif kind == "checkpoint":
            output = int.from_bytes(runtime.checkpoint(state), "little")
        elif kind == "restart":
            state = runtime.restore(runtime.checkpoint(state))
        elif kind == "decode":
            try:
                output = list(runtime.restore(request["wire"].to_bytes(5, "little")).memory)
            except ValueError:
                output = None
        else:
            raise ValueError("unknown operation")
        results.append({"id": request["id"], "kind": kind,
                        "state": snapshot(state), "output": output})
    return results


def reject_duplicate_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result


def decode_rows(raw):
    if type(raw) is not bytes or len(raw) > 4 * 1024**2 or not raw.endswith(b"\n"):
        raise ValueError("bad bounded oracle output")
    def reject_constant(value):
        raise ValueError(f"nonfinite JSON: {value}")
    return [json.loads(line, object_pairs_hook=reject_duplicate_keys,
                       parse_constant=reject_constant) for line in raw.splitlines()]
