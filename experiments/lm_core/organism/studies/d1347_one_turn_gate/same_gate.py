"""d1347 (DESIGN 11.347): ARE TWO GATE RECORDS THE SAME? (passive)
usage: same_gate.py A.json B.json
Compares the two records value for value: numbers exactly, lists in order, the same keys. Only "seconds", the wall
time of the job, is left out. Prints "same", or "different" with up to twelve places that differ. Return code 0 for
same, 1 for different. The driver first shows that it says "same" of a record against itself and "different" of the
pacemaker's stored life against the exact cycle's stored life of the same seed (G-C2)."""
import json
import sys

LEFT_OUT = ("seconds",)


def differences(a, b, where, found):
    if len(found) >= 12:
        return
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b)):
            if k not in a or k not in b:
                found.append(f"{where}/{k}: only in {'A' if k in a else 'B'}")
            else:
                differences(a[k], b[k], f"{where}/{k}", found)
    elif isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            found.append(f"{where}: lengths {len(a)} and {len(b)}")
        else:
            for i, (x, y) in enumerate(zip(a, b)):
                differences(x, y, f"{where}[{i}]", found)
    elif type(a) is not type(b) or a != b:
        found.append(f"{where}: {a!r} and {b!r}")


def main(argv):
    a, b = (json.load(open(p)) for p in argv[:2])
    for k in LEFT_OUT:
        a.pop(k, None)
        b.pop(k, None)
    found = []
    differences(a, b, "", found)
    if not found:
        print("same")
        return 0
    print("different")
    for line in found[:12]:
        print("  ", line)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
