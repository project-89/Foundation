#!/usr/bin/env python3
"""Score d237 (DESIGN 11.19, P1-P6) and d238 (11.20, Q1-Q4) exactly as declared, and tabulate every arm.
usage: analyze_d237.py [--d237 DIR] [--d238 DIR]"""

from __future__ import annotations

import argparse
import glob
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.join(os.path.dirname(HERE), "v09", "artifacts", "v014_dev")
SEEDS = list(range(101, 109))
SUITES = ("memorize", "retain", "ladder", "similar")


def load(d):
    rows = {}
    for f in glob.glob(os.path.join(d, "*.json")):
        b = os.path.basename(f)[:-5]
        parts = b.split("_")
        if parts[0] not in SUITES:
            continue
        suite, seed, variant = parts[0], int(parts[-1]), "_".join(parts[1:-1])
        rows[(suite, variant, seed)] = json.load(open(f))
    return rows


def rank(x):
    x = np.asarray(x, float)
    order = x.argsort()
    r = np.empty(len(x))
    r[order] = np.arange(len(x))
    for v in np.unique(x):           # average ranks over ties
        m = x == v
        r[m] = r[m].mean()
    return r


def spearman(a, b):
    return float(np.corrcoef(rank(a), rank(b))[0, 1])


def routing_of(r):
    return next(r[k] for k in ("routing", "routing_native", "routing_A12") if k in r)


def eval_leak(r):
    lk = routing_of(r).get("leak")
    return None if not lk else lk["eval"]["leak"]


def fmt(x, n=3):
    return " -  " if x is None else f"{x:.{n}f}"


def table(rows, variants):
    out = {}
    for v in variants:
        line = {}
        m = [rows[("memorize", v, s)] for s in SEEDS if ("memorize", v, s) in rows]
        if m:
            line["memorize"] = {"n": len(m), "pass": sum(bool(r["pass"]) for r in m),
                                "native": float(np.mean([r["native"] for r in m])),
                                "frozen": float(np.mean([r["frozen"] for r in m])),
                                "shuffled": float(np.mean([r["shuffled"] for r in m])),
                                "leak": float(np.mean([eval_leak(r) for r in m if eval_leak(r) is not None]))
                                if any(eval_leak(r) is not None for r in m) else None,
                                "carved": [((r["routing_native"].get("address") or {}).get("carved")) for r in m]}
        t = [rows[("retain", v, s)] for s in SEEDS if ("retain", v, s) in rows]
        if t:
            line["retain"] = {"n": len(t), "retain_pass": sum(bool(r["retain_pass"]) for r in t),
                              "revise_pass": sum(bool(r["revise_pass"]) for r in t),
                              "A": float(np.mean([r["A_after_A"] for r in t])),
                              "B": float(np.mean([r["B_after_B"] for r in t])),
                              "A_kept": [None if r["A_kept"] is None else round(r["A_kept"], 2) for r in t],
                              "leak": float(np.mean([eval_leak(r) for r in t if eval_leak(r) is not None]))
                              if any(eval_leak(r) is not None for r in t) else None}
        l = [rows[("ladder", v, s)] for s in SEEDS if ("ladder", v, s) in rows]
        if l:
            line["ladder"] = {"n": len(l), "A12_pass": sum(r["A12"] >= 0.70 for r in l),
                              "A12": float(np.mean([r["A12"] for r in l])), "A24": float(np.mean([r["A24"] for r in l])),
                              "no_accept_A12": [round(((r["routing_A12"].get("address") or {}).get("no_accept_rate", 0)), 2)
                                                for r in l]}
        s_ = [rows[("similar", v, s)] for s in SEEDS if ("similar", v, s) in rows]
        if s_:
            line["similar"] = {"n": len(s_), "A_kept": float(np.mean([r["A_kept"] for r in s_ if r["A_kept"] is not None]))
                               if any(r["A_kept"] is not None for r in s_) else None,
                               "S": float(np.mean([r["S_after_S"] for r in s_]))}
        out[v] = line
    return out


def show(tab):
    for v, line in tab.items():
        m, t, l, s = (line.get(k) for k in SUITES)
        print(f"{v:16s}", end="")
        if m:
            print(f" memorize {m['pass']}/{m['n']} native {m['native']:.3f} (frozen {m['frozen']:.3f} shuffled "
                  f"{m['shuffled']:.3f}) leak {fmt(m['leak'])} carved {m['carved']}", end="")
        print()
        if t:
            print(f"{'':16s} retain {t['retain_pass']}/{t['n']} revise {t['revise_pass']}/{t['n']} A {t['A']:.3f} B "
                  f"{t['B']:.3f} A_kept {t['A_kept']} leak {fmt(t['leak'])}")
        if l:
            print(f"{'':16s} ladder A12 {l['A12_pass']}/{l['n']} mean {l['A12']:.3f} A24 {l['A24']:.3f} no-accept(A12) "
                  f"{l['no_accept_A12']}")
        if s:
            print(f"{'':16s} similar A_kept {fmt(s['A_kept'])} S {s['S']:.3f}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--d237", default=os.path.join(ART, "d237_filing"))
    ap.add_argument("--d238", default=os.path.join(ART, "d238_switch", "runs"))
    a = ap.parse_args()
    r7 = load(a.d237)
    V7 = ["hard", "soft", "living", "sr-resQ", "sr-resQ-cal", "lv-resQ", "lv-resQ-cal", "sr-resC", "sr-resC-cal",
          "lv-resC", "lv-resC-cal"]
    t7 = table(r7, V7)
    print("== d237 (all arms; means over seeds; pass counts per declared criterion) ==")
    show(t7)
    print("\n== d237 predictions (DESIGN 11.19) ==")
    mp = lambda v: t7.get(v, {}).get("memorize", {})  # noqa: E731
    p1 = all(mp(v).get("pass", 0) >= 6 for v in ("sr-resQ", "sr-resQ-cal"))
    print(f"P1 sr-resQ memorize >= 6/8 at both vigilances: {mp('sr-resQ').get('pass')}/{mp('sr-resQ').get('n')}, "
          f"{mp('sr-resQ-cal').get('pass')}/{mp('sr-resQ-cal').get('n')} -> {'HOLDS' if p1 else 'FAILS'}")
    p2 = all(mp("lv-resQ" + x).get("pass", 0) < mp("sr-resQ" + x).get("pass", 0) for x in ("", "-cal"))
    print(f"P2 lv-resQ passes fewer than sr-resQ at each vigilance: 0.5 {mp('lv-resQ').get('pass')} vs "
          f"{mp('sr-resQ').get('pass')}; cal {mp('lv-resQ-cal').get('pass')} vs {mp('sr-resQ-cal').get('pass')} -> "
          f"{'HOLDS' if p2 else 'FAILS'}")
    c_arms = ("sr-resC", "sr-resC-cal", "lv-resC", "lv-resC-cal")
    p3 = all(mp(v).get("n", 0) - mp(v).get("pass", 0) >= 6 and (mp(v).get("leak") or 0) >= 0.6 for v in c_arms)
    print("P3 C arms fail memorize on >= 6/8 with eval leak >= 0.6: " + "; ".join(
        f"{v} fail {mp(v).get('n', 0) - mp(v).get('pass', 0)}/{mp(v).get('n')} leak {fmt(mp(v).get('leak'))}"
        for v in c_arms) + f" -> {'HOLDS' if p3 else 'FAILS'}")
    def carved_over(v):
        return sum(1 for c in mp(v).get("carved", []) if c is not None and c > 6)
    na = {v: t7.get(v, {}).get("ladder", {}).get("no_accept_A12", []) for v in V7}
    p4a = all(carved_over(v) >= 6 for v in ("sr-resQ", "sr-resC", "lv-resQ", "lv-resC"))
    p4b = all(np.mean(na[v]) > 0.10 for v in ("sr-resQ", "sr-resC", "lv-resQ", "lv-resC") if na[v])
    p4c = all(np.mean([c for c in mp(v + "-cal").get("carved", []) if c is not None])
              < np.mean([c for c in mp(v).get("carved", []) if c is not None])
              for v in ("sr-resQ", "sr-resC", "lv-resQ", "lv-resC"))
    print(f"P4 at 0.5: carved > 6 on >= 6/8 ({ {v: carved_over(v) for v in ('sr-resQ', 'sr-resC', 'lv-resQ', 'lv-resC')} }); "
          f"A12 no-accept > 0.10 ({ {v: round(float(np.mean(na[v])), 3) for v in ('sr-resQ', 'sr-resC', 'lv-resQ', 'lv-resC') if na[v]} }); "
          f"fewer carved at 0.401: {p4c} -> {'HOLDS' if (p4a and p4b and p4c) else 'FAILS'}")
    qc = [v for v in V7 if v not in ("hard", "soft", "living")]
    p5 = all(t7.get(v, {}).get("retain", {}).get("retain_pass", 0) <= 3 for v in qc)
    print("P5 no Q/C arm passes retain on > 3/8: " + ", ".join(
        f"{v} {t7.get(v, {}).get('retain', {}).get('retain_pass')}" for v in qc) + f" -> {'HOLDS' if p5 else 'FAILS'}")
    acc, lk = [], []
    for (suite, v, s), r in r7.items():
        if suite == "memorize" and eval_leak(r) is not None:
            acc.append(r["native"])
            lk.append(eval_leak(r))
    rho = spearman(acc, lk) if len(acc) > 3 else None
    print(f"P6 Spearman(native, eval leak) over {len(acc)} memorize runs = {fmt(rho)} -> "
          f"{'HOLDS' if rho is not None and rho <= -0.5 else 'FAILS'}")
    r8 = load(a.d238)
    if r8:
        V8 = ["sr-resC-L4", "sr-resC-cal-L4", "lv-resC-L4", "lv-resC-cal-L4"]
        t8 = table(r8, V8)
        print("\n== d238 (lam* = 4) ==")
        show(t8)
        print("\n== d238 predictions (DESIGN 11.20) ==")
        twin = {v: v[:-3] for v in V8}
        q1 = all((t8[v].get("memorize", {}).get("leak") or 9) <= 0.25 for v in V8)
        print("Q1 eval leak <= 0.25 (memorize): " + "; ".join(
            f"{v} {fmt(t8[v].get('memorize', {}).get('leak'))} (lam-1 twin {fmt(t7.get(twin[v], {}).get('memorize', {}).get('leak'))})"
            for v in V8) + f" -> {'HOLDS' if q1 else 'FAILS'}")
        q2 = all(t8[v].get("memorize", {}).get("pass", 0) >= 6 for v in ("sr-resC-cal-L4", "lv-resC-cal-L4"))
        print(f"Q2 cal-L4 memorize >= 6/8: sr {t8['sr-resC-cal-L4'].get('memorize', {}).get('pass')}, lv "
              f"{t8['lv-resC-cal-L4'].get('memorize', {}).get('pass')} -> {'HOLDS' if q2 else 'FAILS'}")
        rp = t8["lv-resC-cal-L4"].get("retain", {}).get("retain_pass", 0)
        rp1 = t7.get("lv-resC-cal", {}).get("retain", {}).get("retain_pass", 0)
        print(f"Q3 lv-resC-cal-L4 retain >= 5/8 and > its lam-1 twin: {rp} vs {rp1} -> "
              f"{'HOLDS' if rp >= 5 and rp > rp1 else 'FAILS'}")
        a12 = t8["lv-resC-cal-L4"].get("ladder", {}).get("A12_pass", 0)
        print(f"Q4 lv-resC-cal-L4 A12 >= 0.70 on >= 5/8: {a12} -> {'HOLDS' if a12 >= 5 else 'FAILS'}")


if __name__ == "__main__":
    main()
