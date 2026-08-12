"""Static organism worker.

Protocol: stdin is GSI1 || model[4] || u16be(request length) || request.
stdout is the six-byte canonical response.  No evaluator or item metadata can
fit in the input grammar.  This worker uses no filesystem, network, clock,
randomness, PID, cache, service, or IPC API after process start.
"""

import sys


def _deny(event, _args):
    if event.startswith(("open", "os.", "socket.", "subprocess.", "ctypes.")):
        raise RuntimeError("ambient capability denied")


sys.addaudithook(_deny)


def _signed(value):
    return value - 256 if value >= 128 else value


def _main():
    raw = sys.stdin.buffer.read(4096)
    if len(raw) < 10 or raw[:4] != b"GSI1":
        raise SystemExit(64)
    model = raw[4:8]
    length = int.from_bytes(raw[8:10], "big")
    request = raw[10:]
    if length != len(request) or len(request) != 12:
        raise SystemExit(65)
    if request[:8] != b"GSMCC12\x00" or request[8] != 1 or request[9] not in (0, 1):
        raise SystemExit(66)
    if model[3] not in (1, 2):
        raise SystemExit(67)
    frame_0, frame_1 = _signed(request[10]), _signed(request[11])
    score = _signed(model[0]) * frame_0 + _signed(model[1]) * frame_1 + _signed(model[2])
    distinction = 0 if score < 0 else 1
    outcome = 2 if request[9] == 1 else ((model[3] >> distinction) & 1)
    sys.stdout.buffer.write(b"GSO1" + bytes((distinction, outcome)))
    sys.stdout.buffer.flush()


if __name__ == "__main__":
    _main()
