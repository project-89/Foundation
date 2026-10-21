#!/usr/bin/env python3
"""Score d237 (DESIGN 11.19, P1-P6), d238 (11.20, Q1-Q4), d239 (11.21, R1-R3), d241 (11.23, M1-M5) and d243 (11.24,
V1-V5), d245 (11.26, X1-X4), d246 (11.27, G1-G4), d247 (11.28, E1-E4), d248 (11.30, F1-F4; FE secondary), d249 (11.31,
C1-C4), d250 (11.32, E1-E4) and d251 (11.34, H1-H5) exactly as declared, and tabulate every arm.
usage: analyze_d237.py [--d237 DIR] [--d238 DIR] [--d239 DIR] [--d241 DIR] [--d241-probe DIR] [--d243 DIR]
                       [--d243-probe DIR]"""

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
    ap.add_argument("--d239", default=os.path.join(ART, "d239_lockin"))
    ap.add_argument("--d241", default=os.path.join(ART, "d241_match_tracking"))
    ap.add_argument("--d241-probe", dest="d241_probe", default=os.path.join(ART, "d241_match_tracking", "probe"))
    ap.add_argument("--d243", default=os.path.join(ART, "d243_maturity_vigilance"))
    ap.add_argument("--d243-probe", dest="d243_probe", default=os.path.join(ART, "d243_maturity_vigilance", "probe"))
    ap.add_argument("--d245", default=os.path.join(ART, "d245_exhaustive", "dev"))
    ap.add_argument("--d245-fresh", dest="d245_fresh", default=os.path.join(ART, "d245_exhaustive", "fresh"))
    ap.add_argument("--d246", default=os.path.join(ART, "d246_graded", "dev"))
    ap.add_argument("--d246-fresh", dest="d246_fresh", default=os.path.join(ART, "d246_graded", "fresh"))
    ap.add_argument("--d247", default=os.path.join(ART, "d247_encoding", "dev"))
    ap.add_argument("--d247-fresh", dest="d247_fresh", default=os.path.join(ART, "d247_encoding", "fresh"))
    ap.add_argument("--d248", default=os.path.join(ART, "d248_two_level", "dev"))
    ap.add_argument("--d248-fresh", dest="d248_fresh", default=os.path.join(ART, "d248_two_level", "fresh"))
    ap.add_argument("--d249", default=os.path.join(ART, "d249_merge", "dev"))
    ap.add_argument("--d249-fresh", dest="d249_fresh", default=os.path.join(ART, "d249_merge", "fresh"))
    ap.add_argument("--d250", default=os.path.join(ART, "d250_evidence_gate", "dev"))
    ap.add_argument("--d250-fresh", dest="d250_fresh", default=os.path.join(ART, "d250_evidence_gate", "fresh"))
    ap.add_argument("--d251", default=os.path.join(ART, "d251_remembered_action", "dev"))
    ap.add_argument("--d251-fresh", dest="d251_fresh", default=os.path.join(ART, "d251_remembered_action", "fresh"))
    ap.add_argument("--d253", default=os.path.join(ART, "d253_clear", "dev"))
    ap.add_argument("--d253-fresh", dest="d253_fresh", default=os.path.join(ART, "d253_clear", "fresh"))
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
    r9 = load(a.d239)
    if r9:
        V9 = ["living-LI", "living-long", "lv-resQ-cal-LI", "lv-resC-cal-L4-LI"]
        t9 = table(r9, V9)
        print("\n== d239 (lock-in EP; read carry-over) ==")
        show(t9)
        print("\n== d239 predictions (DESIGN 11.21) ==")

        def paired(v):
            pairs = [(r9[("memorize", v, s)]["native"], r7[("memorize", "living", s)]["native"]) for s in SEEDS
                     if ("memorize", v, s) in r9 and ("memorize", "living", s) in r7]
            return sum(x > y for x, y in pairs), len(pairs)
        for name, v in (("R1 EP drift", "living-LI"), ("R2 carry-over", "living-long")):
            k, n = paired(v)
            print(f"{name}: {v} memorize native > living's on {k}/{n} seeds (paired) -> {'HOLDS' if k >= 6 else 'FAILS'}")
        twins = {"lv-resQ-cal-LI": t7.get("lv-resQ-cal", {}), "lv-resC-cal-L4-LI": (t8 if r8 else {}).get("lv-resC-cal-L4", {})}
        ok3, parts = True, []
        for v, tw in twins.items():
            m9, mt = t9[v].get("memorize", {}), tw.get("memorize", {})
            rt9, rtt = t9[v].get("retain", {}), tw.get("retain", {})
            if not (m9 and mt and rt9 and rtt):
                ok3 = False
                parts.append(f"{v} incomplete")
                continue
            d = m9["native"] - mt["native"]
            dr = rt9["retain_pass"] - rtt["retain_pass"]
            ok3 = ok3 and abs(d) <= 0.05 and abs(dr) <= 1
            parts.append(f"{v} native {m9['native']:.3f} vs twin {mt['native']:.3f} ({d:+.3f}); retain {rt9['retain_pass']} "
                         f"vs {rtt['retain_pass']}")
        print("R3 no cost to the physical arms (native within 0.05, retain passes within 1): " + "; ".join(parts)
              + f" -> {'HOLDS' if ok3 else 'FAILS'}")
    r41 = load(a.d241)
    if r41:
        V41 = ["lv-resC-cal-L4-MT", "sr-resC-cal-L4-MT", "lv-resQ-cal-MT"]
        t41 = table(r41, V41)
        t8_ = t8 if r8 else {}
        tw = {"lv-resC-cal-L4-MT": t8_.get("lv-resC-cal-L4", {}), "sr-resC-cal-L4-MT": t8_.get("sr-resC-cal-L4", {}),
              "lv-resQ-cal-MT": t7.get("lv-resQ-cal", {})}
        print("\n== d241 (match tracking) ==")
        show(t41)
        for v in V41:
            mt = [((r41[("retain", v, s)]["routing"].get("address") or {}).get("mt_events", 0)) for s in SEEDS
                  if ("retain", v, s) in r41]
            print(f"{'':16s} retain match-tracking events per run {mt}")
        print("\n== d241 predictions (DESIGN 11.23) ==")
        g = lambda tab, v, suite, key: tab.get(v, {}).get(suite, {}).get(key)  # noqa: E731
        m1 = g(t41, "lv-resC-cal-L4-MT", "retain", "retain_pass") or 0
        print(f"M1 lv-resC-cal-L4-MT retain >= 5/8: {m1} (twin {g(tw, 'lv-resC-cal-L4-MT', 'retain', 'retain_pass')}) "
              f"-> {'HOLDS' if m1 >= 5 else 'FAILS'}")

        def mean_kept(line):
            ks = [k for k in (line.get("retain", {}).get("A_kept") or []) if k is not None]
            return float(np.mean(ks)) if ks else None
        ok2, p2 = True, []
        for v in V41:
            a_, b_ = mean_kept(t41.get(v, {})), mean_kept(tw[v])
            ok2 = ok2 and a_ is not None and b_ is not None and a_ - b_ >= 0.25
            p2.append(f"{v} {fmt(a_, 2)} vs {fmt(b_, 2)}")
        print("M2 mean A_kept >= twin + 0.25: " + "; ".join(p2) + f" -> {'HOLDS' if ok2 else 'FAILS'}")
        ok3, p3 = True, []
        for v in V41:
            n_, nt = g(t41, v, "memorize", "native"), g(tw, v, "memorize", "native")
            a12, a12t = g(t41, v, "ladder", "A12_pass"), g(tw, v, "ladder", "A12_pass")
            ok3 = ok3 and None not in (n_, nt, a12, a12t) and abs(n_ - nt) <= 0.05 and a12 >= a12t - 1
            p3.append(f"{v} native {fmt(n_)} vs {fmt(nt)}, A12 {a12} vs {a12t}")
        print("M3 native within 0.05 and A12 passes >= twin - 1: " + "; ".join(p3) + f" -> {'HOLDS' if ok3 else 'FAILS'}")
        ok4, p4 = True, []
        for v in V41:
            rv, rvt = g(t41, v, "retain", "revise_pass"), g(tw, v, "retain", "revise_pass")
            ok4 = ok4 and None not in (rv, rvt) and rv >= rvt - 1
            p4.append(f"{v} {rv} vs {rvt}")
        print("M4 revise passes >= twin - 1: " + "; ".join(p4) + f" -> {'HOLDS' if ok4 else 'FAILS'}")
        probe = sorted(glob.glob(os.path.join(a.d241_probe, "retain_probe_lv-resC-cal-L4-MT_*.json")))
        gains = [json.load(open(f)) for f in probe]
        gains = [r["A_restoreA"] - r["A_after_B"] for r in gains]
        k5 = sum(x < 0.10 for x in gains)
        print(f"M5 probe: restoring A adds < 0.10 on >= 6/8 (lv-resC-cal-L4-MT): {k5}/{len(gains)} "
              f"{[round(x, 3) for x in gains]} -> {'HOLDS' if k5 >= 6 and len(gains) == 8 else 'FAILS'}")
    r43 = load(a.d243)
    if r43:
        V43 = ["lv-resC-cal-L4-MV", "lv-resC-cal-L4-MV583", "sr-resC-cal-L4-MV"]
        t43 = table(r43, V43)
        t8_ = t8 if r8 else {}
        tw = {"lv-resC-cal-L4-MV": t8_.get("lv-resC-cal-L4", {}), "lv-resC-cal-L4-MV583": t8_.get("lv-resC-cal-L4", {}),
              "sr-resC-cal-L4-MV": t8_.get("sr-resC-cal-L4", {})}
        print("\n== d243 (maturity vigilance) ==")
        show(t43)
        print("\n== d243 predictions (DESIGN 11.24) ==")
        g = lambda tab, v, suite, key: tab.get(v, {}).get(suite, {}).get(key)  # noqa: E731
        for name, v in (("V1", "lv-resC-cal-L4-MV"), ("V1b", "lv-resC-cal-L4-MV583")):
            k = g(t43, v, "retain", "retain_pass") or 0
            print(f"{name} {v} retain >= 5/8: {k} (twin {g(tw, v, 'retain', 'retain_pass')}) -> "
                  f"{'HOLDS' if k >= 5 else 'FAILS'}")
        kept = {v: [k for k in (g(t43, v, "retain", "A_kept") or []) if k is not None] for v in V43}
        for name, vs in (("V2", ("lv-resC-cal-L4-MV", "sr-resC-cal-L4-MV")), ("V2b", ("lv-resC-cal-L4-MV583",))):
            ok2 = all(kept[v] and np.mean(kept[v]) >= 0.80 for v in vs)
            print(f"{name} mean A_kept >= 0.80: " + "; ".join(
                f"{v} {np.mean(kept[v]):.2f}" if kept[v] else f"{v} -" for v in vs) + f" -> {'HOLDS' if ok2 else 'FAILS'}")
        ok3, p3 = True, []
        for v in V43:
            n_, nt = g(t43, v, "memorize", "native"), g(tw, v, "memorize", "native")
            a12, a12t = g(t43, v, "ladder", "A12_pass"), g(tw, v, "ladder", "A12_pass")
            ok3 = ok3 and None not in (n_, nt, a12, a12t) and abs(n_ - nt) <= 0.05 and a12 >= a12t - 1
            p3.append(f"{v} native {fmt(n_)} vs {fmt(nt)}, A12 {a12} vs {a12t}")
        print("V3 native within 0.05 and A12 passes >= twin - 1: " + "; ".join(p3) + f" -> {'HOLDS' if ok3 else 'FAILS'}")
        ok4, p4 = True, []
        for v in V43:
            rv, rvt = g(t43, v, "retain", "revise_pass"), g(tw, v, "retain", "revise_pass")
            ok4 = ok4 and None not in (rv, rvt) and rv >= rvt - 1
            p4.append(f"{v} {rv} vs {rvt}")
        print("V4 revise passes >= twin - 1: " + "; ".join(p4) + f" -> {'HOLDS' if ok4 else 'FAILS'}")
        pr = [json.load(open(f)) for f in sorted(glob.glob(os.path.join(a.d243_probe,
                                                                          "retain_probe_lv-resC-cal-L4-MV_*.json")))]
        coll = [r["B_into_A_registers"] / max(r["B_accepted"], 1) for r in pr]
        gain = [r["A_restoreA"] - r["A_after_B"] for r in pr]
        k5a, k5b = sum(c <= 0.05 for c in coll), sum(x < 0.10 for x in gain)
        print(f"V5 probe (lv-resC-cal-L4-MV): collisions <= 0.05 on {k5a}/{len(pr)} {[round(c, 3) for c in coll]}; "
              f"restoring A adds < 0.10 on {k5b}/{len(pr)} {[round(x, 3) for x in gain]} -> "
              f"{'HOLDS' if len(pr) == 8 and k5a >= 6 and k5b >= 6 else 'FAILS'}")
    for label, d, seeds in (("dev", a.d245, SEEDS), ("fresh", a.d245_fresh, list(range(117, 125)))):
        r45 = load(d)
        if not r45:
            continue
        v, tw = "lv-resC-cal-L4-MV583-X", "lv-resC-cal-L4-MV583"
        ref = load(os.path.join(ART, "d243_maturity_vigilance")) if label == "dev" else {}
        rows = [r45[("retain", v, s)] for s in seeds if ("retain", v, s) in r45]
        mem = [r45[("memorize", v, s)]["native"] for s in seeds if ("memorize", v, s) in r45]
        memt = [ref[("memorize", tw, s)]["native"] for s in seeds if ("memorize", tw, s) in ref]
        na = [(r["routing"].get("address") or {}).get("no_accept", 0) for r in rows]
        kept = [r["A_kept"] for r in rows if r["A_kept"] is not None]
        rp = sum(bool(r["retain_pass"]) for r in rows)
        print(f"\n== d245 {label} (exhaustive search) ==\n{v}: retain {rp}/{len(rows)}, A kept {np.mean(kept):.2f} "
              f"{[round(k, 2) for k in kept]}, B {np.mean([r['B_after_B'] for r in rows]):.2f}, no-accepts {na}, "
              f"revise {sum(bool(r['revise_pass']) for r in rows)}/{len(rows)}; memorize {fmt(np.mean(mem) if mem else None)}"
              f" vs MV583 {fmt(np.mean(memt) if memt else None)}")
        if label == "dev":
            lad = [r45[("ladder", v, s)]["A12"] for s in seeds if ("ladder", v, s) in r45]
            print(f"X1 dev retain >= 6/8: {rp} -> {'HOLDS' if rp >= 6 and len(rows) == 8 else 'FAILS'}")
            print(f"X3 no-accepts <= 2 per retain run on >= 6/8: {sum(n <= 2 for n in na)} -> "
                  f"{'HOLDS' if sum(n <= 2 for n in na) >= 6 else 'FAILS'}")
            print(f"X4 memorize within 0.05 of MV583 and A12 >= 0.70 on >= 6/8: {np.mean(mem) - np.mean(memt):+.3f}, "
                  f"{sum(x >= 0.70 for x in lad)}/{len(lad)} -> "
                  f"{'HOLDS' if abs(np.mean(mem) - np.mean(memt)) <= 0.05 and sum(x >= 0.70 for x in lad) >= 6 else 'FAILS'}")
        else:
            print(f"X2 fresh retain >= 5/8 with A kept >= 0.85 (mean): {rp}, {np.mean(kept):.2f} -> "
                  f"{'HOLDS' if rp >= 5 and np.mean(kept) >= 0.85 and len(rows) == 8 else 'FAILS'}")
    ref43 = load(os.path.join(ART, "d243_maturity_vigilance"))
    for label, d, seeds in (("dev", a.d246, SEEDS), ("fresh", a.d246_fresh, list(range(125, 133)))):
        r46 = load(d)
        if not r46:
            continue
        v, tw = "lv-resC-cal-L4-GV", "lv-resC-cal-L4-MV583"
        rows = [r46[("retain", v, s)] for s in seeds if ("retain", v, s) in r46]
        mems = [r46[("memorize", v, s)] for s in seeds if ("memorize", v, s) in r46]
        na = [(r["routing"].get("address") or {}).get("no_accept", 0) for r in rows]
        kept = [r["A_kept"] for r in rows if r["A_kept"] is not None]
        rp = sum(bool(r["retain_pass"]) for r in rows)
        carved = [(m["routing_native"].get("address") or {}).get("carved") for m in mems]
        print(f"\n== d246 {label} (graded vigilance) ==\n{v}: retain {rp}/{len(rows)}, A kept {np.mean(kept):.2f} "
              f"{[round(k, 2) for k in kept]}, B {np.mean([r['B_after_B'] for r in rows]):.2f} "
              f"{[round(r['B_after_B'], 2) for r in rows]}, no-accepts {na}, revise "
              f"{sum(bool(r['revise_pass']) for r in rows)}/{len(rows)}; memorize "
              f"{np.mean([m['native'] for m in mems]):.3f}, carved {carved}")
        if label == "dev":
            tr = [ref43[("retain", tw, s)] for s in seeds]
            tm = [ref43[("memorize", tw, s)] for s in seeds if ("memorize", tw, s) in ref43]
            tw_na = [(r["routing"].get("address") or {}).get("no_accept", 0) for r in tr]
            tw_car = [(m["routing_native"].get("address") or {}).get("carved") for m in tm]
            lad = [r46[("ladder", v, s)]["A12"] for s in seeds if ("ladder", v, s) in r46]
            g1 = np.mean(carved) <= 7 and np.mean(carved) < np.mean(tw_car)
            print(f"G1 memorize carved <= 7 (mean) and below MV583's: {np.mean(carved):.2f} vs {np.mean(tw_car):.2f} -> "
                  f"{'HOLDS' if g1 else 'FAILS'}")
            g2 = np.median(na) <= 0.5 * np.median(tw_na)
            print(f"G2 median retain no-accepts <= half of MV583's: {np.median(na)} vs {np.median(tw_na)} -> "
                  f"{'HOLDS' if g2 else 'FAILS'}")
            print(f"G3a dev retain >= 6/8: {rp} -> {'HOLDS' if rp >= 6 and len(rows) == 8 else 'FAILS'}")
            dn = np.mean([m["native"] for m in mems]) - np.mean([m["native"] for m in tm])
            print(f"G4 memorize within 0.05 of MV583 and A12 >= 0.70 on >= 6/8: {dn:+.3f}, {sum(x >= 0.70 for x in lad)}/"
                  f"{len(lad)} -> {'HOLDS' if abs(dn) <= 0.05 and sum(x >= 0.70 for x in lad) >= 6 else 'FAILS'}")
        else:
            print(f"G3b fresh retain >= 5/8 with A kept >= 0.85 (mean): {rp}, {np.mean(kept):.2f} -> "
                  f"{'HOLDS' if rp >= 5 and np.mean(kept) >= 0.85 and len(rows) == 8 else 'FAILS'}")
    r47, r47f = load(a.d247), load(a.d247_fresh)
    if r47:
        E, R = "lv-resC-cal-L4-MV583-E", "lv-resC-cal-L4-MV583-R"
        t47 = table(r47, [E, R])
        print("\n== d247 (route, then recall; E = encoding mode, R = its twin) ==")
        show(t47)

        def stats(rows_, v, seeds):
            ret = [rows_[("retain", v, s)] for s in seeds if ("retain", v, s) in rows_]
            mem = [rows_[("memorize", v, s)] for s in seeds if ("memorize", v, s) in rows_]
            lad = [rows_[("ladder", v, s)]["A12"] for s in seeds if ("ladder", v, s) in rows_]
            return {"retain": sum(bool(r["retain_pass"]) for r in ret), "n": len(ret),
                    "kept": float(np.mean([r["A_kept"] for r in ret if r["A_kept"] is not None])) if ret else None,
                    "noacc": [(r["routing"].get("address") or {}).get("no_accept", 0) for r in ret],
                    "carved": [(m["routing_native"].get("address") or {}).get("carved") for m in mem],
                    "native": float(np.mean([m["native"] for m in mem])) if mem else None, "a12": lad}
        e, r_ = stats(r47, E, SEEDS), stats(r47, R, SEEDS)
        print(f"E: no-accepts {e['noacc']} carved {e['carved']}; R: no-accepts {r_['noacc']} carved {r_['carved']}")
        e1 = e["carved"] and r_["carved"] and np.mean(e["carved"]) <= np.mean(r_["carved"]) - 1.0
        print(f"E1 memorize carved (mean) <= R's - 1: {np.mean(e['carved']):.2f} vs {np.mean(r_['carved']):.2f} -> "
              f"{'HOLDS' if e1 else 'FAILS'}")
        e2 = e["noacc"] and r_["noacc"] and np.median(e["noacc"]) <= 0.5 * np.median(r_["noacc"])
        print(f"E2 median retain no-accepts <= half of R's: {np.median(e['noacc'])} vs {np.median(r_['noacc'])} -> "
              f"{'HOLDS' if e2 else 'FAILS'}")
        print(f"E3a dev retain >= 6/8: {e['retain']}/{e['n']} (R {r_['retain']}/{r_['n']}), A kept {fmt(e['kept'], 2)} -> "
              f"{'HOLDS' if e['retain'] >= 6 and e['n'] == 8 else 'FAILS'}")
        if r47f:
            f_ = stats(r47f, E, list(range(133, 141)))
            print(f"E3b fresh (133-140) retain >= 5/8 with A kept >= 0.85: {f_['retain']}/{f_['n']}, {fmt(f_['kept'], 2)}, "
                  f"no-accepts {f_['noacc']} -> "
                  f"{'HOLDS' if f_['retain'] >= 5 and (f_['kept'] or 0) >= 0.85 and f_['n'] == 8 else 'FAILS'}")
        e4 = None not in (e["native"], r_["native"]) and abs(e["native"] - r_["native"]) <= 0.05 and \
            sum(x >= 0.70 for x in e["a12"]) >= 6
        print(f"E4 memorize within 0.05 of R and A12 >= 0.70 on >= 6/8: {fmt(e['native'])} vs {fmt(r_['native'])}, "
              f"{sum(x >= 0.70 for x in e['a12'])}/{len(e['a12'])} -> {'HOLDS' if e4 else 'FAILS'}")
    r48, r48f = load(a.d248), load(a.d248_fresh)
    if r48:
        F, FE, TW = "lv-resC-cal-L4-MV583-F", "lv-resC-cal-L4-MV583-FE", "lv-resC-cal-L4-MV583"
        t48 = table(r48, [F, FE])
        print("\n== d248 (two-level filing: familiar or new first, then which register) ==")
        show(t48)

        def stats48(rows_, v, seeds):
            ret = [rows_[("retain", v, s)] for s in seeds if ("retain", v, s) in rows_]
            mem = [rows_[("memorize", v, s)] for s in seeds if ("memorize", v, s) in rows_]
            lad = [rows_[("ladder", v, s)]["A12"] for s in seeds if ("ladder", v, s) in rows_]
            return {"retain": sum(bool(r["retain_pass"]) for r in ret), "n": len(ret),
                    "kept": float(np.mean([r["A_kept"] for r in ret if r["A_kept"] is not None])) if ret else None,
                    "B": [round(r["B_after_B"], 2) for r in ret],
                    "noacc": [(r["routing"].get("address") or {}).get("no_accept", 0) for r in ret],
                    "carved": [(m["routing_native"].get("address") or {}).get("carved") for m in mem],
                    "native": float(np.mean([m["native"] for m in mem])) if mem else None, "a12": lad,
                    "revise": sum(bool(r["revise_pass"]) for r in ret)}
        f, tw = stats48(r48, F, SEEDS), stats48(ref43, TW, SEEDS)
        for name, s_ in (("F", f), ("FE", stats48(r48, FE, SEEDS)), ("MV583 (d243)", tw)):
            if s_["n"] or s_["carved"]:
                print(f"{name}: retain {s_['retain']}/{s_['n']}, A kept {fmt(s_['kept'], 2)}, B {s_['B']}, no-accepts "
                      f"{s_['noacc']}, revise {s_['revise']}/{s_['n']}; memorize {fmt(s_['native'])} carved {s_['carved']}; "
                      f"A12 {[round(x, 3) for x in s_['a12']]}")
        f1 = f["carved"] and np.mean(f["carved"]) <= 7.0 and np.mean(f["carved"]) < np.mean(tw["carved"])
        print(f"F1 memorize carved (mean) <= 7 and below MV583's: {np.mean(f['carved']):.2f} vs "
              f"{np.mean(tw['carved']):.2f} -> {'HOLDS' if f1 else 'FAILS'}")
        f2 = f["noacc"] and np.median(f["noacc"]) <= 2
        print(f"F2 median retain no-accepts <= 2: {np.median(f['noacc'])} (MV583 {np.median(tw['noacc'])}) -> "
              f"{'HOLDS' if f2 else 'FAILS'}")
        print(f"F3a dev retain >= 6/8: {f['retain']}/{f['n']} -> {'HOLDS' if f['retain'] >= 6 and f['n'] == 8 else 'FAILS'}")
        f4 = None not in (f["native"], tw["native"]) and abs(f["native"] - tw["native"]) <= 0.05 and \
            sum(x >= 0.70 for x in f["a12"]) >= 6
        print(f"F4 memorize within 0.05 of MV583 and A12 >= 0.70 on >= 6/8: {fmt(f['native'])} vs {fmt(tw['native'])}, "
              f"{sum(x >= 0.70 for x in f['a12'])}/{len(f['a12'])} -> {'HOLDS' if f4 else 'FAILS'}")
        fe = stats48(r48, FE, SEEDS)
        if fe["n"]:
            fe4 = fe["native"] is not None and abs(fe["native"] - tw["native"]) <= 0.05 and \
                sum(x >= 0.70 for x in fe["a12"]) >= 6
            print(f"FE (secondary): FE2 median no-accepts <= 2: {np.median(fe['noacc'])} -> "
                  f"{'HOLDS' if np.median(fe['noacc']) <= 2 else 'FAILS'}; FE3a dev retain >= 6/8: {fe['retain']}/{fe['n']} "
                  f"-> {'HOLDS' if fe['retain'] >= 6 and fe['n'] == 8 else 'FAILS'}; FE4: {fmt(fe['native'])}, "
                  f"{sum(x >= 0.70 for x in fe['a12'])}/{len(fe['a12'])} -> {'HOLDS' if fe4 else 'FAILS'}")
        r49, r49f = load(a.d249), load(a.d249_fresh)
        if r49:
            FEMS, FMS, FS = "lv-resC-cal-L4-MV583-FEMS", "lv-resC-cal-L4-MV583-FMS", "lv-resC-cal-L4-MV583-FS"
            t49 = table(r49, [FEMS, FMS, FS])
            print("\n== d249 (consolidation: merge duplicates, recycle stale young registers) ==")
            show(t49)
            fe_ = stats48(r48, FE, SEEDS)
            rows49 = {v: stats48(r49, v, SEEDS) for v in (FEMS, FMS, FS)}
            for v, s_ in rows49.items():
                if s_["n"]:
                    ret = [r49[("retain", v, s)] for s in SEEDS if ("retain", v, s) in r49]
                    ad = [(r["routing"].get("address") or {}) for r in ret]
                    print(f"{v}: retain {s_['retain']}/{s_['n']}, A kept {fmt(s_['kept'], 2)}, B {s_['B']}, no-accepts "
                          f"{s_['noacc']}, merges {[d.get('merges', 0) for d in ad]}, evictions "
                          f"{[d.get('evictions', 0) for d in ad]}, revise {s_['revise']}/{s_['n']}; memorize "
                          f"{fmt(s_['native'])} carved {s_['carved']}; A12 {[round(x, 3) for x in s_['a12']]}")
            p = rows49[FEMS]
            c1 = p["noacc"] and np.median(p["noacc"]) <= 2
            print(f"C1 FEMS median retain no-accepts <= 2: {np.median(p['noacc'])} (FE {np.median(fe_['noacc'])}) -> "
                  f"{'HOLDS' if c1 else 'FAILS'}")
            print(f"C2a FEMS dev retain >= 6/8: {p['retain']}/{p['n']} -> "
                  f"{'HOLDS' if p['retain'] >= 6 and p['n'] == 8 else 'FAILS'}")
            if r49f:
                pf = stats48(r49f, FEMS, list(range(157, 165)))
                print(f"C2b FEMS fresh (157-164) retain >= 6/8 with A kept >= 0.85: {pf['retain']}/{pf['n']}, "
                      f"{fmt(pf['kept'], 2)}, B {pf['B']}, no-accepts {pf['noacc']}, memorize {fmt(pf['native'])} -> "
                      f"{'HOLDS' if pf['retain'] >= 6 and (pf['kept'] or 0) >= 0.85 and pf['n'] == 8 else 'FAILS'}")
            c3 = None not in (p["native"], fe_["native"]) and p["native"] >= fe_["native"] - 0.05 and \
                sum(x >= 0.70 for x in p["a12"]) >= 6 and p["revise"] >= fe_["revise"] - 1
            print(f"C3 FEMS memorize >= FE - 0.05, A12 >= 0.70 on >= 6/8, revise >= FE - 1: {fmt(p['native'])} vs "
                  f"{fmt(fe_['native'])}, {sum(x >= 0.70 for x in p['a12'])}/{len(p['a12'])}, revise {p['revise']} vs "
                  f"{fe_['revise']} -> {'HOLDS' if c3 else 'FAILS'}")
            print(f"C4 FEMS mean A kept >= 0.85 (dev): {fmt(p['kept'], 2)} -> "
                  f"{'HOLDS' if (p['kept'] or 0) >= 0.85 else 'FAILS'}")
            r50, r50f = load(a.d250), load(a.d250_fresh)
            if r50:
                G = "lv-resC-cal-L4-MV583-FEMSG"
                print("\n== d250 (evidence-gated revision) ==")
                show(table(r50, [G]))
                q = stats48(r50, G, SEEDS)
                ret = [r50[("retain", G, s)] for s in SEEDS if ("retain", G, s) in r50]
                kept = [r["A_kept"] for r in ret]
                ad = [(r["routing"].get("address") or {}) for r in ret]
                print(f"{G}: retain {q['retain']}/{q['n']}, A kept {[round(k, 2) for k in kept]}, B {q['B']}, no-accepts "
                      f"{q['noacc']}, gate refiled/held/opened {[(d.get('eg_refiled', 0), d.get('eg_held', 0), d.get('eg_opened', 0)) for d in ad]}, "
                      f"revise {q['revise']}/{q['n']} (new rule {[round(r['revision']['changed_new_rule'], 2) for r in ret]}); "
                      f"memorize {fmt(q['native'])} carved {q['carved']}; A12 {[round(x, 3) for x in q['a12']]}")
                e1 = sum(k >= 0.85 for k in kept) >= 7
                print(f"E1 A kept >= 0.85 on >= 7/8 dev: {sum(k >= 0.85 for k in kept)}/{len(kept)} (FEMS "
                      f"{sum(r49[('retain', FEMS, s)]['A_kept'] >= 0.85 for s in SEEDS)}) -> {'HOLDS' if e1 else 'FAILS'}")
                print(f"E2a dev retain >= 7/8: {q['retain']}/{q['n']} -> {'HOLDS' if q['retain'] >= 7 and q['n'] == 8 else 'FAILS'}")
                if r50f:
                    qf = stats48(r50f, G, list(range(165, 173)))
                    print(f"E2b fresh (165-172) retain >= 6/8 with A kept >= 0.90: {qf['retain']}/{qf['n']}, "
                          f"{fmt(qf['kept'], 2)}, B {qf['B']}, no-accepts {qf['noacc']}, memorize {fmt(qf['native'])} -> "
                          f"{'HOLDS' if qf['retain'] >= 6 and (qf['kept'] or 0) >= 0.90 and qf['n'] == 8 else 'FAILS'}")
                print(f"E3 revise >= FEMS - 1: {q['revise']} vs {p['revise']} -> {'HOLDS' if q['revise'] >= p['revise'] - 1 else 'FAILS'}")
                mb, mbp = float(np.mean(q["B"])), float(np.mean(p["B"]))
                e4 = None not in (q["native"], p["native"]) and q["native"] >= p["native"] - 0.05 and \
                    sum(x >= 0.70 for x in q["a12"]) >= 6 and mb >= mbp - 0.05
                print(f"E4 memorize >= FEMS - 0.05, A12 >= 0.70 on >= 6/8, B >= FEMS - 0.05: {fmt(q['native'])} vs "
                      f"{fmt(p['native'])}, {sum(x >= 0.70 for x in q['a12'])}/{len(q['a12'])}, B {mb:.3f} vs {mbp:.3f} -> "
                      f"{'HOLDS' if e4 else 'FAILS'}")
            r51, r51f = load(a.d251), load(a.d251_fresh)
            if r51:
                G, G4, FR = "lv-resC-cal-L4-MV583-FEMSG", "lv-resC-cal-L4-MV583-FEMSG4", list(range(173, 181))
                print("\n== d251 (the evidence gate counting only failures of the remembered action) ==")
                show(table(r51, [FEMS, G, G4]))
                diff = [(v, s) for v, old in ((FEMS, r49), (G, r50)) for s in SEEDS
                        if ("retain", v, s) in r51 and ("retain", v, s) in old and
                        any(r51[("retain", v, s)][k] != old[("retain", v, s)][k]
                            for k in ("retain_pass", "revise_pass", "A_kept", "B_after_B"))]
                print(f"R0 dev twins re-run (FEMS, FEMSG retain) reproduce d249/d250: {'YES' if not diff else f'NO {diff}'}")

                def arm51(rows_, v, seeds):
                    s_ = stats48(rows_, v, seeds)
                    ret = [rows_[("retain", v, s)] for s in seeds if ("retain", v, s) in rows_]
                    ad = [(r["routing"].get("address") or {}) for r in ret]
                    s_["kept_l"] = [r["A_kept"] for r in ret]
                    s_["new"] = [round(r["revision"]["changed_new_rule"], 2) for r in ret]
                    s_["gate"] = [tuple(d.get(k, 0) for k in ("eg_refiled", "eg_held", "eg_opened", "eg_read_errors"))
                                  for d in ad]
                    s_["mB"] = float(np.mean(s_["B"])) if s_["B"] else None
                    return s_

                d4, dG, dF = (arm51(r51, v, SEEDS) for v in (G4, G, FEMS))
                fF = arm51(r49, FEMS, SEEDS)                      # FEMS dev memorize and ladder (d249, not re-run)
                f4, fG, fF2 = (arm51(r51f, v, FR) for v in (G4, G, FEMS))
                for name, s_ in (("FEMSG4 dev", d4), ("FEMSG dev", dG), ("FEMS dev", dF), ("FEMSG4 fresh", f4),
                                 ("FEMSG fresh", fG), ("FEMS fresh", fF2)):
                    if s_["n"]:
                        print(f"{name}: retain {s_['retain']}/{s_['n']}, A kept {[round(k, 2) for k in s_['kept_l']]}, "
                              f"B {s_['B']}, revise {s_['revise']}/{s_['n']} (new rule {s_['new']}), gate "
                              f"refiled/held/opened/read-errors {s_['gate']}; memorize {fmt(s_['native'])}; "
                              f"A12 {[round(x, 3) for x in s_['a12']]}")
                full = d4["n"] == 8 and all(s_["n"] == 8 for s_ in (f4, fG, fF2))
                k_d, k_f = sum(k >= 0.85 for k in d4["kept_l"]), sum(k >= 0.85 for k in f4["kept_l"])
                print(f"H1 A kept >= 0.85 on >= 7/8 dev and >= 7/8 fresh: {k_d}/{d4['n']}, {k_f}/{f4['n']} -> "
                      f"{'HOLDS' if full and k_d >= 7 and k_f >= 7 else 'FAILS'}")
                print(f"H2a dev retain >= 7/8: {d4['retain']}/{d4['n']} -> "
                      f"{'HOLDS' if d4['retain'] >= 7 and d4['n'] == 8 else 'FAILS'}")
                h2b = full and f4["retain"] >= 6 and (f4["kept"] or 0) >= 0.90
                print(f"H2b fresh (173-180) retain >= 6/8 with mean A kept >= 0.90: {f4['retain']}/{f4['n']}, "
                      f"{fmt(f4['kept'], 2)} -> {'HOLDS' if h2b else 'FAILS'}")
                print(f"H3a dev revise >= FEMS - 1: {d4['revise']} vs {dF['revise']} -> "
                      f"{'HOLDS' if d4['n'] == 8 and d4['revise'] >= dF['revise'] - 1 else 'FAILS'}")
                print(f"H3b fresh revise >= FEMS fresh - 1: {f4['revise']} vs {fF2['revise']} -> "
                      f"{'HOLDS' if full and f4['revise'] >= fF2['revise'] - 1 else 'FAILS'}")
                h4 = full and d4["revise"] >= dG["revise"] and f4["revise"] >= fG["revise"] and \
                    d4["revise"] + f4["revise"] > dG["revise"] + fG["revise"]
                print(f"H4 revise >= FEMSG on each set and more in total: dev {d4['revise']} vs {dG['revise']}, fresh "
                      f"{f4['revise']} vs {fG['revise']} -> {'HOLDS' if h4 else 'FAILS'}")
                vals = (d4["native"], fF["native"], f4["native"], fF2["native"], d4["mB"], dF["mB"], f4["mB"], fF2["mB"])
                h5 = full and None not in vals and d4["native"] >= fF["native"] - 0.05 and \
                    f4["native"] >= fF2["native"] - 0.05 and sum(x >= 0.70 for x in d4["a12"]) >= 6 and \
                    d4["mB"] >= dF["mB"] - 0.05 and f4["mB"] >= fF2["mB"] - 0.05
                print(f"H5 memorize >= FEMS - 0.05 (dev, fresh), A12 >= 0.70 on >= 6/8, B >= FEMS - 0.05 (dev, fresh): "
                      f"{fmt(d4['native'])} vs {fmt(fF['native'])}, {fmt(f4['native'])} vs {fmt(fF2['native'])}, "
                      f"{sum(x >= 0.70 for x in d4['a12'])}/{len(d4['a12'])}, B {fmt(d4['mB'])} vs {fmt(dF['mB'])}, "
                      f"{fmt(f4['mB'])} vs {fmt(fF2['mB'])} -> {'HOLDS' if h5 else 'FAILS'}")
            r53, r53f = load(a.d253), load(a.d253_fresh)
            if r53:
                G, GW, FW = "lv-resC-cal-L4-MV583-FEMSG", "lv-resC-cal-L4-MV583-FEMSGW", "lv-resC-cal-L4-MV583-FEMSW"
                FR3 = list(range(181, 189))
                print("\n== d253 (the between-item clear) ==")
                show(table(r53, [GW, FW]))

                def arm53(rows_, v, seeds):
                    s_ = stats48(rows_, v, seeds)
                    ret = [rows_[("retain", v, s)] for s in seeds if ("retain", v, s) in rows_]
                    s_["kept_l"] = [r["A_kept"] for r in ret]
                    s_["new"] = [round(r["revision"]["changed_new_rule"], 2) for r in ret]
                    s_["opened"] = [(r["routing"].get("address") or {}).get("eg_opened", 0) for r in ret]
                    s_["mB"] = float(np.mean(s_["B"])) if s_["B"] else None
                    return s_

                dGW, dFW = arm53(r53, GW, SEEDS), arm53(r53, FW, SEEDS)
                dG, dF = arm53(r51, G, SEEDS), arm53(r51, FEMS, SEEDS)       # retain twins, re-run in d251 (R0)
                mG = arm53(r50, G, SEEDS)                                     # FEMSG memorize and ladder (d250)
                fGW, fG, fFW, fF = (arm53(r53f, v, FR3) for v in (GW, G, FW, FEMS))
                for name, s_ in (("FEMSG-W dev", dGW), ("FEMSG dev", dG), ("FEMS-W dev", dFW), ("FEMS dev", dF),
                                 ("FEMSG-W fresh", fGW), ("FEMSG fresh", fG), ("FEMS-W fresh", fFW), ("FEMS fresh", fF)):
                    if s_["n"]:
                        print(f"{name}: retain {s_['retain']}/{s_['n']}, A kept {[round(k, 2) for k in s_['kept_l']]}, "
                              f"B {s_['B']}, revise {s_['revise']}/{s_['n']} (new rule {s_['new']}), gate opened "
                              f"{s_['opened']}; memorize {fmt(s_['native'])}; A12 {[round(x, 3) for x in s_['a12']]}")
                full = all(s_["n"] == 8 for s_ in (dGW, dFW, fGW, fG, fFW, fF))
                k1 = full and dGW["revise"] >= dF["revise"] - 1 and fGW["revise"] >= fF["revise"] - 1
                print(f"K1 FEMSG-W revise >= FEMS - 1 on dev and fresh: dev {dGW['revise']} vs {dF['revise']}, fresh "
                      f"{fGW['revise']} vs {fF['revise']} -> {'HOLDS' if k1 else 'FAILS'}")
                k2 = full and dGW["revise"] > dG["revise"] and fGW["revise"] > fG["revise"]
                print(f"K2 FEMSG-W revise > FEMSG on dev and on fresh: dev {dGW['revise']} vs {dG['revise']}, fresh "
                      f"{fGW['revise']} vs {fG['revise']} -> {'HOLDS' if k2 else 'FAILS'}")
                k3 = full and dGW["retain"] >= 7 and fGW["retain"] >= 6 and (fGW["kept"] or 0) >= 0.90
                print(f"K3 FEMSG-W retain >= 7/8 dev, >= 6/8 fresh with mean A kept >= 0.90: {dGW['retain']}/8, "
                      f"{fGW['retain']}/8, {fmt(fGW['kept'], 2)} -> {'HOLDS' if k3 else 'FAILS'}")
                kd, kf = sum(k >= 0.85 for k in dGW["kept_l"]), sum(k >= 0.85 for k in fGW["kept_l"])
                print(f"K4 A kept >= 0.85 on >= 7/8 dev and fresh: {kd}/{dGW['n']}, {kf}/{fGW['n']} -> "
                      f"{'HOLDS' if full and kd >= 7 and kf >= 7 else 'FAILS'}")
                vals = (dGW["native"], mG["native"], fGW["native"], fG["native"], dGW["mB"], dG["mB"], fGW["mB"], fG["mB"])
                k5 = full and None not in vals and dGW["native"] >= mG["native"] - 0.05 and \
                    fGW["native"] >= fG["native"] - 0.05 and sum(x >= 0.70 for x in dGW["a12"]) >= 6 and \
                    dGW["mB"] >= dG["mB"] - 0.05 and fGW["mB"] >= fG["mB"] - 0.05
                print(f"K5 memorize >= FEMSG - 0.05 (dev, fresh), A12 >= 0.70 on >= 6/8, B >= FEMSG - 0.05 (dev, fresh): "
                      f"{fmt(dGW['native'])} vs {fmt(mG['native'])}, {fmt(fGW['native'])} vs {fmt(fG['native'])}, "
                      f"{sum(x >= 0.70 for x in dGW['a12'])}/{len(dGW['a12'])}, B {fmt(dGW['mB'])} vs {fmt(dG['mB'])}, "
                      f"{fmt(fGW['mB'])} vs {fmt(fG['mB'])} -> {'HOLDS' if k5 else 'FAILS'}")
                print(f"S1 FEMS-W revise >= FEMS on each set: dev {dFW['revise']} vs {dF['revise']}, fresh {fFW['revise']} vs "
                      f"{fF['revise']} -> {'HOLDS' if full and dFW['revise'] >= dF['revise'] and fFW['revise'] >= fF['revise'] else 'FAILS'}")
                print(f"S2 FEMS-W retain >= FEMS on each set: dev {dFW['retain']} vs {dF['retain']}, fresh {fFW['retain']} vs "
                      f"{fF['retain']} -> {'HOLDS' if full and dFW['retain'] >= dF['retain'] and fFW['retain'] >= fF['retain'] else 'FAILS'}")
                m1 = sum(o >= 1 for o in dGW["opened"])
                print(f"M1 FEMSG-W's gate opens on >= 6/8 dev runs (FEMSG {sum(o >= 1 for o in dG['opened'])}/8): {m1}/8 -> "
                      f"{'HOLDS' if m1 >= 6 else 'FAILS'}")
        for name, v, seeds in (("F3b", F, list(range(141, 149))), ("FE3b", FE, list(range(149, 157)))):
            ff = stats48(r48f, v, seeds) if r48f else {"n": 0}
            if ff["n"]:
                print(f"{name} fresh ({seeds[0]}-{seeds[-1]}) retain >= 5/8 with A kept >= 0.85: {ff['retain']}/{ff['n']}, "
                      f"{fmt(ff['kept'], 2)}, B {ff['B']}, no-accepts {ff['noacc']}, memorize {fmt(ff['native'])} carved "
                      f"{ff['carved']} -> {'HOLDS' if ff['retain'] >= 5 and (ff['kept'] or 0) >= 0.85 and ff['n'] == 8 else 'FAILS'}")


if __name__ == "__main__":
    main()
