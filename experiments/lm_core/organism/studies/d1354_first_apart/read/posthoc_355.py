"""Post hoc, after the one read of 11.354 (read_1354.txt): two descriptions from the stored JSON files. No line.
(1) each life's evaluation: targets, the context cues' own answers, fillers, the two nulls.
(2) for two lives on one noise path, the first training sequence at which their records of the target answer differ
    (the record is one 0 or 1 a sequence; equal records do not prove equal lives).
usage: posthoc_355.py D1354 D1352"""
import json, sys
d54, d52 = sys.argv[1] + "/runs", sys.argv[2] + "/runs"
where = {f"B107_t{t}": d52 for t in (0, 1, 2)} | {f"B107_t{t}": d54 for t in (3, 4)} | {f"F107_t{t}": d52 for t in (0, 1, 2)}
where |= {f"{a}107_t{t}": d54 for a in ("FK", "PK") for t in range(6)} | {"KT107_t2": d54}
J = {n: json.load(open(f"{r}/{n}.json")) for n, r in where.items()}


def num(x):
    if isinstance(x, dict):
        x = x.get("target", x.get("acc"))
    return x


print("(1) evaluation at 256 per combination: targets; context cues' own answers; fillers; shuffled null; frozen null; homes")
for n in sorted(J, key=lambda s: (s.split("107")[0], s)):
    j = J[n]; e = j["eval"]
    print(f"   {n}: {e['target']:.4f}; {e['context']:.4f}; {e['filler']:.4f}; {num(j['shuffled']):.3f}; {num(j['frozen']):.3f}; {j['in_use']}")


def first_diff(a, b):
    ca, cb = J[a]["train_curve"], J[b]["train_curve"]
    return next((i for i, (x, y) in enumerate(zip(ca, cb)) if x != y), None)


print("(2) first training sequence (of 4,096, counted from 0) at which the two records differ; 'never' = equal throughout")
pairs = [("F", "FK", (0, 1, 2)), ("B", "F", (0, 1, 2)), ("B", "FK", (0, 1, 2, 3, 4)), ("B", "PK", (0, 1, 2, 3, 4)), ("FK", "PK", range(6)), ("B", "KT", (2,))]
for a, b, ts in pairs:
    out = []
    for t in ts:
        i = first_diff(f"{a}107_t{t}", f"{b}107_t{t}")
        out.append(f"path {t}: {'never' if i is None else i}")
    print(f"   {a} against {b}: " + "; ".join(out))
