#!/usr/bin/env python3
"""DESIGN 11.52 diagnostics (dev seed 101, no claim): the memory is there; the race cannot find it.
IW (FEMSG + lit-only inhibition + the between-item clear) learns by reward only (96 presentations per cue), as the
11.51 ladders do, at 16 registers (A12) and 64 registers (A24), width 16. Then:
  census    every carving at 64 registers classified when it happens: a first carving, or a duplicate whose cue's home
            key was below its bar (a familiarity miss) or that the evidence gate's refile made (judged familiar first)
  trace     every frozen recall (6 per cue) traced: the winner, its owner (the cue it accepted most in training), the
            best key match, the first register to light and when, the previous winner
  capacity  recall at 64 registers with all but k carved registers quenched in the competitions (branch_quench):
            the k the cue drives hardest (the familiarity read), or the cue's own registers plus random others
usage: diag_race_11_52.py [--out DIR]   (writes DIR/*.json and DIR/report.txt)"""

from __future__ import annotations

import argparse
import collections
import json
import os
import pickle
import time

import numpy as np

import gate_life as GL
import test_minimal_scaffold as T
from physical_filing import VIS
from world1 import make_bandit_world

ARM = "lv-resC-cal-L4-MV583-FEMSGIW"
SEED, PER_CUE, RECALLS = 101, 96, 6
OUT = os.path.join(T.ROOT, "v09", "artifacts", "v014_dev", "d268_race")


def body(R):
    T.BODY_EXTRA.clear()
    T.BODY_EXTRA.update(n_hidden=2 * R, modules=R)


def train(R, n, census=False):
    """The ladder's training, with every acceptance logged (register -> cue counts) and, if asked, every carving
    classified before the presentation changes anything."""
    body(R)
    w = make_bandit_world(SEED, n_ladder_max=96)
    sc = T.make(SEED, ARM, w, n)
    rng = np.random.default_rng([SEED, 7, n])
    order = [c for c in w.cues(f"A{n}") for _ in range(PER_CUE)]
    rng.shuffle(order)
    acc_by, homes, rows = collections.defaultdict(collections.Counter), {}, []
    for t, c in enumerate(order):
        noisy, mask = w.present(c, rng, 1)
        if census:
            regs, carved0, fam0 = sc._registers(), sc.carved.copy(), sc.addr_stats.get("familiar", 0)
            pre = {m: (sc.key_match(noisy[0], mask[0], regs[m]), sc._vig(m)) for m in range(sc.n_registers) if carved0[m]}
        GL.teach_one(sc, "bandit", w, c, noisy[0], mask[0])
        if sc._accepted:
            acc_by[sc._current_register][c] += 1
        if census:
            new = [m for m in range(sc.n_registers) if sc.carved[m] and not carved0[m]]
            if new:
                home = [m for m in homes.get(c, []) if m in pre]
                best = max(((pre[m][0], pre[m][1]) for m in home), default=None)
                rows.append({"t": t, "cue": int(c), "had_home": bool(home),
                             "judged_familiar": sc.addr_stats.get("familiar", 0) > fam0,
                             "home_match": None if best is None else round(best[0], 3),
                             "home_bar": None if best is None else best[1]})
                homes.setdefault(c, []).append(new[0])
    owner = {m: acc_by[m].most_common(1)[0][0] for m in range(sc.n_registers) if sc.carved[m] and acc_by[m]}
    return sc, w, owner, rows


def recall_rng(c):
    return np.random.default_rng([4242, c]), np.random.default_rng([4243, c])


def trace(sc, w, owner, n):
    """Every recall traced through the scaffold's own competition (recording draws no noise)."""
    size = (sc.organism.N - VIS) // sc.n_registers
    orig, orig_run = sc._compete, sc.sub.run
    traces, st = [], {"in": False, "parts": []}

    def run(steps, cue=None, cue_mask=None, target=None, nudge=0.0, mu_extra=None, rng=None, record_every=0):
        if not (st["in"] and cue is not None):
            return orig_run(steps, cue, cue_mask, target, nudge, mu_extra, rng, record_every)
        rec = orig_run(steps, cue, cue_mask, target, nudge, mu_extra, rng, 4)
        st["parts"].append(rec)
        return rec if record_every == 4 else np.empty((0,) + sc.sub.w.shape, dtype=np.complex128)

    def compete(cue, mask, mu, rng_, first):
        if not sc._evaluating:
            return orig(cue, mask, mu, rng_, first)
        st["in"], st["parts"] = True, []
        try:
            out = orig(cue, mask, mu, rng_, first)
        finally:
            st["in"] = False
        traces.append(np.concatenate(st["parts"], axis=0))
        return out

    sc._compete, sc.sub.run = compete, run
    rows, prev, regs = [], None, sc._registers()
    try:
        for c in w.cues(f"A{n}"):
            e_rng, dyn = recall_rng(c)
            noisy, mask = w.present(c, e_rng, RECALLS)
            for k in range(RECALLS):
                del traces[:]
                a = sc.present(noisy[k], mask[k], learn=False, rng=dyn)[1]
                full = traces[-1][:, 0, :]
                A = (np.abs(full[:, VIS:]) ** 2).reshape(full.shape[0], sc.n_registers, size).sum(axis=2)
                win = int(np.argmax(np.abs(full[-(sc.record // 4):, VIS:]).reshape(-1, sc.n_registers, size).mean(axis=(0, 2))))
                lit = np.argwhere(A > sc.sub.theta)
                first, t_first = (int(lit[0, 1]), int(lit[0, 0]) * 4) if len(lit) else (None, None)
                carved = [m for m in range(sc.n_registers) if sc.carved[m]]
                km = {m: sc.key_match(noisy[k], mask[k], regs[m]) for m in carved}
                best = max(km, key=km.get)
                rows.append({"cue": int(c), "win": win, "own": owner.get(win) == c, "right": bool(a == w.rule[c]),
                             "best_is_own": owner.get(best) == c, "win_is_best": win == best, "incumbent": win == prev,
                             "first_lit": first, "t_first": t_first, "first_is_win": first == win})
                prev = win
    finally:
        sc._compete, sc.sub.run = orig, orig_run
    return rows


def capacity(sc, w, owner, n):
    regs = sc._registers()
    carved = [m for m in range(sc.n_registers) if sc.carved[m]]
    orig_c, orig_w = sc._compete, sc._winner
    keep, won, out = [None], [], []

    def compete(cue, mask, mu, rng_, first):
        if sc._evaluating and keep[0] is not None:
            mu = mu.copy()
            for m, u in enumerate(regs):
                if m not in keep[0]:
                    mu[u] -= sc.branch_quench
        return orig_c(cue, mask, mu, rng_, first)

    def winner(rec):
        m = orig_w(rec)
        won.append(m)
        return m

    sc._compete, sc._winner = compete, winner
    try:
        for mode in ("screen", "own+random"):
            for k in (1, 2, 4, 8, 16, 32, len(carved)):
                hits = owns = tot = 0
                for c in w.cues(f"A{n}"):
                    e_rng, dyn = recall_rng(c)
                    pick = np.random.default_rng([77, c, k])
                    noisy, mask = w.present(c, e_rng, RECALLS)
                    for r in range(RECALLS):
                        km = sorted(carved, key=lambda m: -sc.key_match(noisy[r], mask[r], regs[m]))
                        if mode == "screen":
                            keep[0] = set(km[:k])
                        else:
                            own = [m for m in carved if owner.get(m) == c]
                            rest = [m for m in carved if m not in own]
                            keep[0] = set(own[:k]) | set(pick.choice(rest, size=min(len(rest), max(0, k - len(own))),
                                                                     replace=False).tolist())
                        del won[:]
                        a = sc.present(noisy[r], mask[r], learn=False, rng=dyn)[1]
                        hits += int(a == w.rule[c])
                        owns += int(owner.get(won[-1]) == c)
                        tot += 1
                out.append({"mode": mode, "k": k, "accuracy": hits / tot, "own_wins": owns / tot})
    finally:
        sc._compete, sc._winner = orig_c, orig_w
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=OUT)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    lines = [f"code: {T.code_version()}"]

    def say(s):
        print(s, flush=True)
        lines.append(s)

    res = {}
    for R, n in ((16, 12), (64, 24)):
        t0 = time.time()
        sc, w, owner, census_rows = train(R, n, census=(R == 64))
        pickle.dump((sc, owner), open(os.path.join(a.out, f"iw_R{R}_A{n}.pkl"), "wb"))
        say(f"R{R} A{n}: trained in {time.time() - t0:.0f}s, carved {int(sc.carved.sum())}")
        if census_rows:
            dup = [r for r in census_rows if r["had_home"]]
            fam = [r for r in dup if r["judged_familiar"]]
            say(f"  census: carvings {len(census_rows)}, first {len(census_rows) - len(dup)}, duplicates {len(dup)}: "
                f"familiarity misses (judged new) {len(dup) - len(fam)}, evidence-gate refiles (judged familiar) {len(fam)}; "
                f"median lesson {np.median([r['t'] for r in dup]):.0f} of {n * PER_CUE}")
        rows = trace(sc, w, owner, n)
        f = lambda key: float(np.mean([r[key] for r in rows]))
        fl = [r for r in rows if r["first_lit"] is not None]
        say(f"  trace: accuracy {f('right'):.2f}; winner own {f('own'):.2f}, best key match {f('win_is_best'):.2f}, "
            f"previous winner {f('incumbent'):.2f}; best key match is own {f('best_is_own'):.2f}; first light at step "
            f"{np.median([r['t_first'] for r in fl]):.0f} (median), first lit wins {np.mean([r['first_is_win'] for r in fl]):.2f}; "
            f"distinct winners {len(set(r['win'] for r in rows))}")
        res[f"R{R}"] = {"census": census_rows, "trace": rows}
        if R == 64:
            sc, owner = pickle.load(open(os.path.join(a.out, f"iw_R{R}_A{n}.pkl"), "rb"))     # as trained, untraced
            cap = capacity(sc, w, owner, n)
            for r in cap:
                say(f"  capacity {r['mode']:10s} k {r['k']:2d}: accuracy {r['accuracy']:.2f}, own wins {r['own_wins']:.2f}")
            res["capacity"] = cap
    json.dump(res, open(os.path.join(a.out, "diag.json"), "w"), default=lambda o: o.item() if isinstance(o, np.generic) else str(o))
    open(os.path.join(a.out, "report.txt"), "w").write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
