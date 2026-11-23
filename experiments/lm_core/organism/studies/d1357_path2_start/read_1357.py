"""11.357's reader (a development probe; no line). usage: read_1357.py D57 NAME=STORED_RUNS_DIR/STORED_NAME ...
e.g. read_1357.py /…/d1357 B=/…/d1352/runs/B107_t2 PK=/…/d1354/runs/PK107_t2 FK=/…/d1354/runs/FK107_t2
For each replay D57/runs/NAME.json.start.pkl:
 the control: its items (sequence, position, cue, home) and its target answers are the stored life's, item for item;
   if not, that replay is not read.
 then, for each context cue: the home that takes it most, and over its presentations from the third on:
   how often another home is lit beside the routed one at the recall's end and at the item's end (and which);
   the routed home's power above the lit threshold at the recall's end; the write gate's value for it;
   the turn of its phase from the recall's end to the item's end and from one run of the item to the next;
   the share of the item's runs after which it is lit;
   the strike: the size of the change of its bells across the item, bands 1, 5 and 6; and how far the slowest bell's
   strikes agree in direction from one presentation to the next (the size of their sum over the sum of their sizes).
Nothing is judged."""
import json
import pickle
import sys
from collections import Counter

import numpy as np


def turn(a, b):
    return abs(float(np.angle(np.exp(1j * (b - a)))))


def main(d57, pairs):
    for pair in pairs:
        name, stored = pair.split("=", 1)
        rec = pickle.load(open(f"{d57}/runs/{name}.json.start.pkl", "rb"))
        rows, n_seq = rec["rows"], rec["asked"]
        print(f"{name}: {len(rows)} items recorded, {n_seq} sequences asked; watched homes {rec['watch']}")
        pres = np.load(stored + ".json.trace.npz")["pres"]; curve = json.load(open(stored + ".json"))["train_curve"]
        mine = np.array([(r["trial"], r["pos"], r["cue"], r["home"]) for r in rows])
        same = len(rows) == n_seq * 33 and np.array_equal(mine, pres[:len(rows), :4])
        tg = [r["rewarded"] for r in rows if r["pos"] == 32]
        same_t = tg == [int(x) for x in curve[:len(tg)]]
        if not (same and same_t):
            bad = next((i for i in range(min(len(mine), len(pres))) if not np.array_equal(mine[i], pres[i, :4])), None)
            print(f"   the control: DIFFERENT (items same: {same}, first differing item {bad}; target answers same: {same_t}); not read")
            continue
        print(f"   the control: same (every item's sequence, position, cue and home, and every target answer, over {n_seq} sequences)")
        thr = None
        ctx_rows = [r for r in rows if r["pos"] == 0]
        print(f"   responds asked per item: {dict(Counter(r['responds'] for r in rows))}; homes in use at the end {rows[-1]['homes_in_use']}")
        multi = [r for r in rows if len(r["lit_recall"]) > 1]
        kind = Counter("context" if r["pos"] == 0 else "target" if r["pos"] == 32 else "filler" for r in multi)
        print(f"   items with more than one home lit at the recall's end: {len(multi)} ({dict(kind)}); with none: "
              f"{sum(1 for r in rows if not r['lit_recall'])}; context items among them by cue: "
              f"{dict(Counter(r['cue'] for r in multi if r['pos'] == 0))}; the lit sets seen most: "
              f"{Counter(tuple(h for h, _, _ in r['lit_recall']) for r in multi).most_common(4)}")
        print("   context: home (share); presentations read; another home lit at the recall's end / at the item's end (which);"
              " power at the recall's end; gate mean (share below 0.5); phase turn recall-to-end, run-to-run (medians);"
              " lit after its runs; strike bands 1, 5, 6; agreement of the slowest bell's strikes; context answers right")
        for k in sorted({r["cue"] for r in ctx_rows}):
            mine_k = [r for r in ctx_rows if r["cue"] == k]
            main_home, m = Counter(r["home"] for r in mine_k).most_common(1)[0]
            use = [r for r in mine_k[2:] if r["home"] == main_home]
            if not use:
                print(f"   context {k}: home {main_home} ({m}/{len(mine_k)}); too few presentations"); continue
            other_r = Counter(h for r in use for h, _, _ in r["lit_recall"] if h != main_home)
            other_e = Counter(h for r in use for h, _, _ in r["lit_end"] if h != main_home)
            n_or = sum(1 for r in use if any(h != main_home for h, _, _ in r["lit_recall"]))
            n_oe = sum(1 for r in use if any(h != main_home for h, _, _ in r["lit_end"]))
            pw = [p for r in use for h, p, _ in r["lit_recall"] if h == main_home]
            unlit = sum(1 for r in use if not any(h == main_home for h, _, _ in r["lit_recall"]))
            gates = [r["gate"] for r in use if r["gate"] is not None]
            t_re = []
            for r in use:
                a = [ph for h, _, ph in r["lit_recall"] if h == main_home]; b = [ph for h, _, ph in r["lit_end"] if h == main_home]
                if a and b:
                    t_re.append(turn(a[0], b[0]))
            t_rr, lit_share, pmean = [], [], []
            for r in use:
                seq = [(p, ph) for _, w in r["runs"] for h, p, ph in w[:1] if h == main_home]
                if len(seq) > 1:
                    t_rr.append(float(np.mean([turn(seq[i][1], seq[i + 1][1]) for i in range(len(seq) - 1)])))
                if seq:
                    lit_share.append(float(np.mean([p for p, _ in seq])))
                    pmean.append(len(seq))
            s = np.array([r["bells_end"] - r["bells_onset"] for r in use])
            size = np.abs(s).mean(axis=0)
            agree = float(abs(s[:, -1].sum()) / max(np.abs(s[:, -1]).sum(), 1e-300))
            print(f"   context {k}: home {main_home} ({m}/{len(mine_k)}); {len(use)}; {n_or} / {n_oe} ({dict(other_r.most_common(3))} / {dict(other_e.most_common(3))});"
                  f" power {np.mean(pw) if pw else float('nan'):.2f} (not lit {unlit}); gate {np.mean(gates) if gates else float('nan'):.2f}"
                  f" ({np.mean([g < 0.5 for g in gates]) if gates else float('nan'):.2f}); turn {np.median(t_re) if t_re else float('nan'):.2f},"
                  f" {np.median(t_rr) if t_rr else float('nan'):.2f}; mean power after its runs {np.mean(lit_share) if lit_share else float('nan'):.2f}"
                  f" ({np.mean(pmean) if pmean else 0:.1f} runs); strike {size[0]:.3f}, {size[-2]:.3f}, {size[-1]:.3f}; agreement {agree:.2f};"
                  f" right {np.mean([r['rewarded'] for r in use]):.2f}")
        k0 = ctx_rows[0]["cue"]
        print(f"   the first context cue ({k0}), each presentation: sequence: routed home; lit at the recall's end (home power phase); lit at the item's end; gate; responds; right")
        for r in [r for r in ctx_rows if r["cue"] == k0][:40]:
            f = lambda L: " ".join(f"{h}:{p:.2f}:{ph:+.2f}" for h, p, ph in L) or "none"
            print(f"      {r['trial']}: {r['home']}; [{f(r['lit_recall'])}]; [{f(r['lit_end'])}]; {r['gate'] if r['gate'] is None else round(r['gate'], 2)}; {r['responds']}; {r['rewarded']}")
        if rec["watch"]:
            print("   the watched homes' slowest bell (size) at the end of sequences 0, 16, 64, 128, 256 and the last:")
            last = {r["trial"]: r for r in rows if r["pos"] == 32}
            for t in [0, 16, 64, 128, 256, max(last)]:
                if t in last:
                    print(f"      {t}: " + "; ".join(f"home {m} {abs(v[-1]):.3f} (band 5 {abs(v[-2]):.3f})" for m, v in last[t]["watch_end"].items()))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2:]))
