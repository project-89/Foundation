"""11.218, a post hoc look (development, no line): the family's homes one by one.

Written AFTER shape_report.py was read. The report found that a target's same-class family homes are of two kinds on
their own class's contexts: some match at about +0.9 and some at about -0.9. This lists, per family home, what could
tell the two kinds apart: wins in training (whole, second half, last win), contexts served at evaluation, the stored
confidence, the home's answer (each action's share of its answer power, as _family_credit reads it), and the
alignment of its key with the target's cue code. PASSIVE: no dynamics are run.

A home is LIVE when its mean match on its own class's contexts is at least 0.30, DARK when it is at most -0.15, and
MIXED otherwise.

usage: python3 shape_homes.py SNAPSHOT_STUDIES RUNS_DIR SEED [SEED ...]"""
import json
import math
import os
import pickle
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def load(studies, runs, seed):
    from lm_core.organism.worlds import make_context_world_k
    base = os.path.join(runs, f"PG_K32_{seed}")
    org = pickle.load(open(base + ".final.pkl", "rb"))
    js = json.load(open(base + ".json"))
    tr = np.load(base + ".json.trace.npz")
    world = make_context_world_k(seed, int(js["K"]), int(js["T"]), width=64)
    return org, js, tr, world


def answer_shares(org, m):
    body = org.body
    codes = np.exp(1j * np.asarray(org.action_codes, dtype=float))
    codes = codes / np.linalg.norm(codes, axis=1, keepdims=True)
    A = body.C[np.ix_(np.asarray(org._mouth_units), body.register_units(m))]
    p = np.sum(np.abs(codes.conj() @ A) ** 2, axis=1)
    total = float(p.sum())
    return (p / total if total > 0 else np.zeros(len(p))), float(np.linalg.norm(A))


def key_alignment(org, world):
    body = org.body
    first, R, W = body.first_hidden, body.registers, body.width
    per = (body.n_units - first) // R
    K = body.C[first:, :W].reshape(R, per, W)
    X = np.exp(1j * np.asarray(world.cue_codes, float))
    nrm = np.linalg.norm(K, axis=2)
    safe = np.where(nrm > 0, nrm, 1.0)
    return (np.abs(np.einsum("rus,qs->ruq", K, X)) / (safe[..., None] * math.sqrt(W))).mean(axis=1)


def homes(studies, runs, seed):
    import shape_probe as sp
    org, js, tr, world = load(studies, runs, seed)
    pres, rows, M = tr["pres"].astype(int), tr["rows"], tr["match"].astype(float)
    K = int(js["K"])
    contexts = list(range(K))
    R = org.body.registers
    n_trials, ctx, targets, fam, cls, wins, wins_late = sp.train_labels(tr["pres"], R, K + int(js["T"]))
    tables = sp.eval_tables(rows, M, targets, contexts, fam, cls)
    align = key_alignment(org, world)
    conf = getattr(org.filing, "confidence", None)
    p1 = pres[pres[:, 1] == 1]
    out = []
    for t in targets:
        tb = tables[t]
        f, Mt, win = tb["family"], tb["M"], tb["winner"]
        classes = np.array([c % 4 for c in contexts])
        onsets = np.concatenate([tb["idx"][c] for c in contexts])
        won = rows.astype(int)[onsets, 3]
        for i, h in enumerate(f):
            c = cls[(t, h)]
            own, oth = Mt[classes == c, i], Mt[classes != c, i]
            mine = p1[(p1[:, 2] == t) & (p1[:, 3] == h)]
            sh, norm = answer_shares(org, h)
            c0 = next(x for x in contexts if x % 4 == c)
            want = int(world.context_rule[(c0, t)])
            kind = "live" if own.mean() >= 0.30 else "dark" if own.mean() <= -0.15 else "mixed"
            out.append({"seed": seed, "t": t, "home": int(h), "cls": int(c), "kind": kind,
                        "own": float(own.mean()), "own_min": float(own.min()), "own_max": float(own.max()),
                        "oth": float(oth.mean()), "oth_max": float(oth.max()),
                        "oth_pos": int(np.sum(oth >= 0.15)),
                        "wins": int(len(mine)), "wins_late": int(np.sum(mine[:, 0] >= n_trials // 2)),
                        "rewarded": int(np.sum(mine[:, 4] > 0)),
                        "last_win": float(mine[:, 0].max() / n_trials) if len(mine) else float("nan"),
                        "first_win": float(mine[:, 0].min() / n_trials) if len(mine) else float("nan"),
                        "serves": int(np.sum(win == h)), "onsets": int(np.sum(won == h)),
                        "conf": float(conf[h]) if conf is not None else float("nan"),
                        "pres": int(org.filing.presentations[h]), "in_use": int(bool(org.filing.in_use[h])),
                        "best": int(np.argmax(sh)), "best_share": float(sh.max()), "want": want,
                        "want_share": float(sh[want]), "ans_norm": norm,
                        "key": float(align[h, t]), "key_best": int(np.argmax(align[h]))})
    return out, float(getattr(org, "sure_line", float("nan")))


def answers_by_kind(studies, runs, seed, recs):
    """S2's measures (shape_probe.answers_space) again, split by the kind of home."""
    import shape_probe as sp
    org, js, tr, world = load(studies, runs, seed)
    body = org.body
    first, R, W = body.first_hidden, body.registers, body.width
    per = (body.n_units - first) // R
    K = int(js["K"])
    wins = sp.train_labels(tr["pres"], R, K + int(js["T"]))[5]
    label = np.where(wins.sum(axis=1) > 0, wins.argmax(axis=1), -1)
    mouth = np.asarray(org._mouth_units)
    A = body.C[mouth, first:].reshape(len(mouth), R, per)
    codes = np.exp(1j * np.asarray(org.action_codes, float)) / math.sqrt(W)
    col = np.linalg.norm(A, axis=0)
    safe = np.where(col > 0, col, 1.0)
    al = np.abs(np.einsum("am,mru->aru", codes.conj(), A) / safe).mean(axis=2)          # (actions, R)
    basis = np.linalg.svd(codes, full_matrices=False)[2]
    inside = ((np.abs(np.einsum("am,mru->aru", basis.conj(), A)) ** 2).sum(axis=0) / (safe ** 2)).mean(axis=1)
    kind = {r["home"]: r["kind"] for r in recs if r["seed"] == seed}
    groups = {"context": [], "live": [], "dark": [], "other": []}
    for s in np.flatnonzero(np.asarray(org.filing.in_use, bool)):
        s = int(s)
        g = "context" if 0 <= label[s] < K and s not in kind else kind.get(s, "other")
        groups[g if g in groups else "other"].append(s)
    for g, hs in groups.items():
        if not hs:
            continue
        hs = np.array(hs)
        print(f"  {seed} {g:>7} {len(hs):3d} | best alignment {al[:, hs].max(axis=0).mean():.3f} (min"
              f" {al[:, hs].max(axis=0).min():.3f}) | inside the four codes {inside[hs].mean():.3f} | column norm"
              f" {col[hs].max(axis=1).mean():.3f} (min {col[hs].max(axis=1).min():.3f})")


def early_history(studies, runs, seed, recs, first_k=4):
    """How a family home began: the context classes of its first rewarded wins on its target, and its answer's two
    largest action shares. Printed per kind (live, dark)."""
    import shape_probe as sp
    org, js, tr, world = load(studies, runs, seed)
    pres = tr["pres"].astype(int)
    n_trials, ctx = sp.train_labels(tr["pres"], org.body.registers, int(js["K"]) + int(js["T"]))[:2]
    p1 = pres[pres[:, 1] == 1]
    out = []
    for r in recs:
        if r["seed"] != seed:
            continue
        mine = p1[(p1[:, 2] == r["t"]) & (p1[:, 3] == r["home"])]
        mine = mine[np.argsort(mine[:, 0])]
        rew = mine[mine[:, 4] > 0]
        cl = ctx[rew[:, 0]] % 4
        early = cl[:first_k]
        sh = np.sort(answer_shares(org, r["home"])[0])[::-1]
        run, best = 0, 0
        for x in mine[:, 4]:                                        # the longest run of rewards in a row
            run = run + 1 if x > 0 else 0
            best = max(best, run)
        out.append({"kind": r["kind"], "home": r["home"], "t": r["t"], "n_rewarded": int(len(rew)),
                    "classes_all": int(len(set(cl.tolist()))), "classes_early": int(len(set(early.tolist()))),
                    "purity_all": float(np.bincount(cl, minlength=4).max() / len(cl)) if len(cl) else float("nan"),
                    "top2": float(sh[0] + sh[1]), "top1": float(sh[0]), "second": float(sh[1]), "longest_run": int(best),
                    "by_class": np.bincount(cl, minlength=4).tolist()})
    for kind in ("live", "dark"):
        g = [o for o in out if o["kind"] == kind]
        if not g:
            continue
        m = lambda k: float(np.nanmean([o[k] for o in g]))
        print(f"  {seed} {kind:>5} {len(g):3d} | first {first_k} rewarded wins on one class {np.mean([o['classes_early'] == 1 for o in g]):.2f}"
              f" | rewarded on 2+ classes {np.mean([o['classes_all'] >= 2 for o in g]):.2f} | largest class's share {m('purity_all'):.3f}"
              f" | answer: largest share {m('top1'):.3f}, second {m('second'):.3f}, two largest {m('top2'):.3f}"
              f" | longest run of rewards {np.median([o['longest_run'] for o in g]):.0f} (min {min(o['longest_run'] for o in g)})")
    return out


def rule_check(recs, sure):
    """The family credit's three conditions (organism.py, _family_credit), read on every dark home: the slot is sure,
    it holds the cue's key, and no action holds half its answer's power. The homes that miss one are listed."""
    dark = [r for r in recs if r["kind"] == "dark"]
    live = [r for r in recs if r["kind"] == "live"]
    is_sure = lambda r: r["conf"] >= sure
    mixed = lambda r: r["best_share"] < 0.5
    print(f"  dark {len(dark)}: sure {sum(map(is_sure, dark))} | no action at half {sum(map(mixed, dark))}"
          f" | both {sum(is_sure(r) and mixed(r) for r in dark)} | key alignment min {min(r['key'] for r in dark):.3f}")
    print(f"  live {len(live)}: sure {sum(map(is_sure, live))} | an action at half {sum(not mixed(r) for r in live)}"
          f" | it is the class's right action {sum((not mixed(r)) and r['best'] == r['want'] for r in live)}")
    for r in dark:
        if not (is_sure(r) and mixed(r)):
            print(f"  exception {r['seed']} t{r['t']} home {r['home']}: confidence {r['conf']:.3f}, largest share {r['best_share']:.3f}"
                  f" (action {r['best']}; the class's right action {r['want']}, share {r['want_share']:.3f}), own {r['own']:+.3f},"
                  f" others {r['oth']:+.3f} (max {r['oth_max']:+.3f}), wins {r['wins']}, rewarded {r['rewarded']}, last win {r['last_win']:.3f}")


def summary(recs, sure):
    print("  case       kind   n | wins late  last  | serves onsets | conf  sure | right-answer share  best  | key   | "
          "own    others")
    for seed in sorted({r["seed"] for r in recs}):
        for t in sorted({r["t"] for r in recs}):
            for kind in ("live", "dark", "mixed"):
                g = [r for r in recs if r["seed"] == seed and r["t"] == t and r["kind"] == kind]
                if not g:
                    continue
                m = lambda k: float(np.mean([r[k] for r in g]))
                right = float(np.mean([r["want_share"] >= 0.5 for r in g]))
                print(f"  {seed} t{t} {kind:>5} {len(g):3d} | {m('wins'):6.0f} {m('wins_late'):6.0f} {m('last_win'):.3f} |"
                      f" {m('serves'):5.2f} {m('onsets'):6.1f} | {m('conf'):.3f} {float(np.mean([r['conf'] >= sure for r in g])):.2f} |"
                      f" {right:.2f}  {m('want_share'):.3f}  {m('best_share'):.3f} | {m('key'):.3f} |"
                      f" {m('own'):+.3f} {m('oth'):+.3f}")


def table(recs):
    print("  seed t  home cls kind  | own   (min   max)  | others (max, n>=0.15) | wins late rewarded first last  | serves"
          " onsets | conf  pres use | best share want share norm | key   best cue")
    for r in recs:
        print(f"  {r['seed']} {r['t']} {r['home']:4d}  {r['cls']}  {r['kind']:>5} | {r['own']:+.3f} ({r['own_min']:+.3f}"
              f" {r['own_max']:+.3f}) | {r['oth']:+.3f} ({r['oth_max']:+.3f}, {r['oth_pos']:2d}) | {r['wins']:5d}"
              f" {r['wins_late']:5d} {r['rewarded']:5d} {r['first_win']:.3f} {r['last_win']:.3f} | {r['serves']:2d}"
              f" {r['onsets']:4d} | {r['conf']:.3f} {r['pres']:6d} {r['in_use']} | {r['best']} {r['best_share']:.3f}"
              f" {r['want']} {r['want_share']:.3f} {r['ans_norm']:.3f} | {r['key']:.3f} {r['key_best']:2d}")


def main(argv):
    studies, runs = argv[0], argv[1]
    sys.path[:0] = [os.path.abspath(os.path.join(studies, "..", "..", "..")),
                    os.path.join(studies, "d326_context_scale"), HERE]
    from lm_core.organism import gate  # noqa: F401
    recs, sure = [], float("nan")
    for seed in [int(s) for s in argv[2:]]:
        r, sure = homes(studies, runs, seed)
        recs += r
    print(f"THE FAMILY'S HOMES BY KIND (post hoc; sure line {sure})")
    summary(recs, sure)
    print("\nS2'S MEASURES BY KIND OF HOME (context homes; a target family's live and dark homes; other slots in use)")
    for seed in [int(x) for x in argv[2:]]:
        answers_by_kind(studies, runs, seed, recs)
    print("\nHOW A FAMILY HOME BEGAN (the classes of its rewarded wins on its target; its answer's two largest shares)")
    hist = []
    for seed in [int(x) for x in argv[2:]]:
        hist += [dict(o, seed=seed) for o in early_history(studies, runs, seed, recs)]
    print("  the dark homes, one by one: seed target home | rewarded wins by class | answer's largest, second share | longest run")
    for o in hist:
        if o["kind"] == "dark":
            print(f"  {o['seed']} {o['t']} {o['home']:4d} | {o['by_class']} | {o['top1']:.3f} {o['second']:.3f} | {o['longest_run']}")
    print("\nTHE FAMILY CREDIT'S CONDITIONS ON THE DARK HOMES (sure, the cue's key, no action at half the answer's power)")
    rule_check(recs, sure)
    print("\nEVERY FAMILY HOME")
    table(recs)


if __name__ == "__main__":
    main(sys.argv[1:])
