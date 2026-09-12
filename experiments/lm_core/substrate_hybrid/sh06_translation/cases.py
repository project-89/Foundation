"""Deterministic implementation fixtures; never task samples or expected answers.

No candidate import or RNG. The future driver gives these same raw bytes to
both implementations and hashes them before/after consumption.
"""

TRIALS = 16384
STEPS = 6


def word(hold, value):
    return bytes((hold, value & 255, value >> 8))


def tapes():
    hold = word(1, 0) * STEPS
    low = word(0, 0) * STEPS
    high = word(0, 65535) * STEPS
    mixed = bytearray()
    # Distinct branch/trial/step coordinates expose order/stride substitutions.
    for branch in range(2):
        for trial in range(TRIALS):
            for step in range(STEPS):
                mixed.extend(word((branch + trial + step) % 3 == 0,
                                  (17011 * branch + 257 * trial + 8191 * step) % 65536))
    result = [hold, low, high, hold * (2 * TRIALS),
              low * TRIALS + high * TRIALS,
              high * TRIALS + low * TRIALS, bytes(mixed)]
    # Only one resample, at each possible position, followed by actual holds.
    for position in range(STEPS):
        for value in (32767, 32768):
            result.append(b"".join(word(int(step != position), value)
                                   for step in range(STEPS)))
    return tuple(result)


def requests():
    rows = []

    def add(kind, **fields):
        # Lean's derived FromJson requires every field, even with defaults.
        rows.append({"id": f"case-{len(rows):04d}", "kind": kind,
                     "memory": [0, 0], "argument": 0, "sample": 0,
                     "cue": False, "observed": False, "cell": 0,
                     "tape": 0, "wire": 0, **fields})

    for argument in sorted(set(range(-65536, 65537, 512)) |
                           {-65535, -32769, -32768, -32767, -1, 1, 32767, 32768, 32769, 65535}):
        add("cutoff", argument=argument)
    for sample in (0, 49151, 49152, 65536, 81920, 81921, 131072):
        add("sense", sample=sample)
    for cue in (False, True):
        for tape in (0, 1, 2, *range(7, 19)):
            add("predict", argument=0, cue=cue, tape=tape)
        for argument in (-32768, -1, 1, 32768):
            add("predict", argument=argument, cue=cue, tape=7)
    # Each independent train case starts from default control, not injected
    # permissions. Compare the inadmissible raw proposal as well as admission.
    for initial, cell, cue, outcome, tape in (
        ([0, 19], 0, False, True, 4),
        ([1, 19], 0, False, True, 4),
        ([0, 19], 0, False, False, 5),
        ([-1, 19], 0, False, False, 5),
        ([19, 0], 1, True, False, 4),
        ([19, 0], 1, True, True, 5),
        ([-32768, 32768], 0, True, True, 6),
        ([32768, -32768], 1, False, False, 6),
    ):
        add("fresh", memory=initial)
        add("train", cell=cell, cue=cue, observed=outcome, tape=tape)
    add("fresh", memory=[0, 0])
    add("acquire", sample=0, observed=True, tape=4)
    add("acquire", sample=131072, observed=False, tape=5)
    add("acquire", sample=65536, observed=True, tape=6)
    add("query", sample=0, cue=False, tape=0)
    add("acquire", sample=131072, observed=True, tape=6)  # pending refusal
    add("query", sample=131072, cue=True, tape=2)         # pending refusal
    add("observe", observed=False)                      # matched consumes
    add("observe", observed=True)                       # absent cannot refill
    add("query", sample=131072, cue=False, tape=0)
    add("observe", observed=True)                       # cell 1 cannot grant
    add("query", sample=65536, cue=False, tape=0)         # ambiguous refusal
    add("query", sample=0, cue=False, tape=0)
    add("observe", observed=True)                       # cell 0 grants 8
    add("observe", observed=False)                      # duplicate no-op
    add("query", sample=131072, cue=True, tape=1)         # active refusal
    add("acquire", sample=0, observed=False, tape=6)      # active refusal
    for tape in (6, 4, 5, 3, 6, 5, 4, 3):
        add("advance", tape=tape)
        add("observe", observed=False)                  # no permission refill
    add("advance", tape=4)                              # ninth refused
    add("restart")
    # Restore after a pending prediction and after an active grant.
    add("query", sample=0, cue=False, tape=0)
    add("restart")
    add("query", sample=0, cue=False, tape=0)
    add("observe", observed=True)
    add("restart")
    for first in (-32768, 0, 32768):
        for second in (-32768, 0, 32768):
            add("fresh", memory=[first, second])
            add("checkpoint")
            add("restart")
    for wire in (0, 65536, 65537, 65536 * 131072, 65537 * 131072, 2**34 - 1):
        add("decode", wire=wire)
    return rows
