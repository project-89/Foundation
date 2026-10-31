"""11.158 patch: `gate_sharpness` q for write_gate "bells" (None as built): the fast bells' pattern p = f^q / sum f^q,
so the loudest echo dominates (q -> infinity: one-hot at the loudest, the successor rule exactly). Off by default."""
import sys

ROOT = sys.argv[1]


def patch(path, pairs):
    s = open(path).read()
    for a, b in pairs:
        c = s.count(a)
        if c != 1:
            raise SystemExit(f"{path}: expected 1 of {a[:90]!r}, found {c}")
        s = s.replace(a, b)
    open(path, "w").write(s)
    print("patched", path)


patch(f"{ROOT}/organism.py", [
    ("    write_gate = None\n    place_judge = None\n",
     "    write_gate = None\n    place_judge = None\n    gate_sharpness = None\n"),
    ("write_floor=0.0, place_judge=None,",
     "write_floor=0.0, place_judge=None, gate_sharpness=None,"),
    ("        self.place_judge = place_judge\n",
     "        self.place_judge = place_judge\n"
     "        if gate_sharpness is not None and (write_gate != \"bells\" or not float(gate_sharpness) > 0.0):\n"
     "            raise ValueError(\"gate_sharpness needs write_gate 'bells' and a positive exponent\")\n"
     "        self.gate_sharpness = None if gate_sharpness is None else float(gate_sharpness)\n"),
    ("            f = self._fast_strikes()\n            total = float(f.sum())\n",
     "            f = self._fast_strikes()\n"
     "            if getattr(self, \"gate_sharpness\", None) is not None:   # `gate_sharpness` (11.158): the loudest echo leads\n"
     "                f = f ** self.gate_sharpness\n"
     "            total = float(f.sum())\n"),
    ("#   slow bells (expectation suppression: the expected arrival is not written); the bank stays a read-only channel.\n",
     "#   slow bells (expectation suppression: the expected arrival is not written); the bank stays a read-only channel.\n"
     "#   `gate_sharpness` q (11.158; None as built): p = f^q / sum f^q, a steeper competition among the fast bells, so the\n"
     "#   loudest echo (the last home) leads and the previous-but-one home's echo stops sharing the prediction (11.155:\n"
     "#   at the first filler that sharing, with the previous target's echo also predicting a random context, left the\n"
     "#   channel at 0.24-0.28). q -> infinity is the successor rule exactly.\n"),
])
