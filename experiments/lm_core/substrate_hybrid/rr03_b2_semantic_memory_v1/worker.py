"""One request, one response, then exit. No evaluator import or path protocol."""
import base64
from hashlib import sha256
import os
import resource
import sys
import time

from . import schema as S
from .memory import Memory, Tapes, costs
from .semantics import execute

WIRE_LIMIT = 2 * S.MAX_BYTES


def handle(raw):
    started = time.monotonic()
    request = S.loads(raw, WIRE_LIMIT)
    S.fields(request, ("checkpoint", "command"))
    if type(request["checkpoint"]) is not str:
        raise ValueError("checkpoint encoding")
    try:
        data = base64.b64decode(request["checkpoint"], validate=True)
    except (ValueError, UnicodeError) as error:
        raise ValueError("base64 checkpoint") from error
    if base64.b64encode(data).decode("ascii") != request["checkpoint"]:
        raise ValueError("noncanonical base64")
    memory = Memory.restore(data)
    tapes, audit = Tapes(), costs()
    result = execute(memory, request["command"], tapes=tapes, audit=audit)
    after = memory.checkpoint()
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    audit.update({"pid": os.getpid(), "restored_sha256": sha256(data).hexdigest(),
                  "checkpoint_sha256": sha256(after).hexdigest(), "checkpoint_bytes": len(after),
                  "byte_budget": memory.config["byte_budget"], "tapes": tapes.audit(),
                  "elapsed_seconds": time.monotonic() - started,
                  "peak_rss_bytes": rss if sys.platform == "darwin" else rss * 1024,
                  "request_bytes": len(raw)})
    response = S.canonical({"checkpoint": base64.b64encode(after).decode("ascii"),
                            "result": result, "audit": audit})
    if len(response) > WIRE_LIMIT:
        raise ValueError("response ceiling")
    return response


def main():
    raw = sys.stdin.buffer.read(WIRE_LIMIT + 1)
    response = handle(raw)
    sys.stdout.buffer.write(response)
    sys.stdout.buffer.flush()


if __name__ == "__main__":
    main()
