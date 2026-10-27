"""d319 trace (DESIGN 11.99, after the outcome): why does a split's parent keep winning in its failure context?

Diagnosis only (the verdict stands). Replays the context world's training on one seed exactly as context_world.py does
(same organism, same order, same draws: the instrumentation only reads state) and records:
  - before every target trial, for each memory in use whose key matches the cue: its key drive and its context drive
    (the part of the bells' push in phase with the key's push, as the step loop computes it, consistency included);
    then who won, the action, the reward;
  - at every split: the parent, the child, and where the child's newborn context row points (the share of its
    weight on each kind of bell row: the parent's, the context memories', the other target memories', the rest),
    and the same shares for the bells as they were at the child's birth and as they were at the race before.
usage: python3 trace_cascade.py SEED OUT.json
"""
import json
import sys
import time

import numpy as np

sys.path[:0] = [__import__("os").path.abspath(__file__ + "/../../../../..")]
from lm_core.organism import gate, keys  # noqa: E402
from lm_core.organism.worlds import make_context_world  # noqa: E402

CORE = {"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": True,
        "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace",
        "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional",
        "mouth_gap": "gap", "surprise_boost": 5.0, "boost_writes": 3, "heat_rule": "confidence", "nudge": 4.0,
        "boost_rule": "count", "mouth_avoid": 3.0, "avoid_keep": 0.8, "explore_heat": 0.0,
        "bank": 384, "bank_source": "slots"}
P, Q, X, Y = 0, 1, 2, 3
PER_COMBO = 192
W, BAR, CONS = 5.0, -0.3, 2.0


def main(seed, out_path):
    t0 = time.time()
    world = make_context_world(seed, width=64)
    org = gate.make_organism(dict(CORE, context_weight=W, context_split_bar=BAR, context_consistency=CONS),
                             world, seed)
    body, sub = org.body, org.substrate
    fh, width = body.first_hidden, body.width
    slot = np.asarray(sub.bank_slot)
    rng = np.random.default_rng([seed, 318])
    combos = [(c, t) for c in (P, Q) for t in (X, Y)]
    order = [combo for combo in combos for _ in range(PER_COMBO)]
    rng.shuffle(order)

    winners = {P: [], Q: [], X: [], Y: []}          # registers that won each cue (rewarded), most recent last
    state = {"context": None, "target": None, "race_x": None}
    splits, trials = [], []

    def x_now():
        return sub.context_read * (sub.bank_state[0] - sub.bank_mean)

    def consistency():
        n = body.context_success_n
        size = np.linalg.norm(body.context_success, axis=1) / np.maximum(1.0 - 0.7 ** n, 1e-12)
        return np.where(n > 0, np.minimum(size, 1.0), 1.0) ** CONS

    def roles(parent):
        """Each bank unit's role, seen from a new memory of `parent`'s cue."""
        recent = lambda cue: set(winners[cue][-6:])
        out = np.full(len(slot), "rest", dtype=object)
        for q, m in enumerate(slot):
            m = int(m)
            if m == parent:
                out[q] = "parent"
            elif m in recent(P):
                out[q] = "P"
            elif m in recent(Q):
                out[q] = "Q"
            elif m in recent(X) or m in recent(Y):
                out[q] = "target"
        return out

    def shares(vec, role, own):
        e = np.abs(vec) ** 2
        e[slot == own] = 0.0
        tot = e.sum()
        return {r: float(e[role == r].sum() / tot) if tot > 0 else 0.0 for r in ("parent", "P", "Q", "target", "rest")}

    def drives(cue, mask):
        """Key and context drive of every memory in use whose key matches the cue (>= 0.25)."""
        pattern = keys.cue_pattern(cue, mask)
        x = x_now()
        g = consistency()
        rows = []
        for m in np.flatnonzero(org.filing.in_use):
            m = int(m)
            units = body.register_units(m)
            match = keys.key_match(body.C, units, width, cue, mask)
            if match < 0.25:
                continue
            kd = body.C[np.ix_(units, np.arange(width))] @ pattern
            xm = np.where(slot != m, x, 0.0)
            cd = g[m] * (body.context_in[units - fh] @ xm)
            inphase = float(np.sum(np.real(cd * np.conj(kd)) / np.maximum(np.abs(kd), 1e-300)))
            rows.append([m, round(match, 4), round(float(np.sum(np.abs(kd))), 4), round(inphase, 4),
                         round(float(np.sum(np.abs(cd))), 4), round(float(g[m]), 3),
                         int(body.context_success_n[m]),
                         round(float(org.filing.confidence[m]) if org.filing.confidence is not None else 0.0, 3)])
        return rows

    split_search = org._split_search

    def traced_split(cue, mask, parent=None):
        before = state["race_x"]
        new = split_search(cue, mask, parent=parent)
        if new is not None:
            role = roles(parent)
            born = body.context_in[body.register_units(new) - fh]
            splits.append({"trial": org._trials, "parent": int(parent), "child": int(new),
                           "context": state["context"], "target": state["target"],
                           "born_row": [shares(r, role, new) for r in born],
                           "bells_at_birth": shares(x_now(), role, new),
                           "bells_at_race": shares(before, role, new) if before is not None else None})
        return new

    org._split_search = traced_split
    respond = org.respond

    def traced_respond(*args, **kw):
        r = respond(*args, **kw)
        state["won"] = int(r.register)
        return r

    org.respond = traced_respond
    for c, t in order:
        noisy, mask = world.present(c, rng, 1)
        _, ok = org.learn_from_reward(noisy[0], mask[0], lambda a, c=c: world.reward(c, a))
        if ok:
            winners[c].append(int(org.current_register))
        noisy, mask = world.present(t, rng, 1)
        state["context"], state["target"] = c, t
        state["race_x"] = x_now().copy()
        cand = drives(noisy[0], mask[0])
        n_split = len(splits)
        action, ok = org.learn_from_reward(noisy[0], mask[0], lambda a, c=c, t=t: world.reward_after(c, t, a))
        if ok:
            winners[t].append(int(org.current_register))
        trials.append({"trial": org._trials, "c": c, "t": t, "won": state["won"],
                       "cur": int(org.current_register), "action": int(action), "ok": bool(ok),
                       "split": len(splits) > n_split, "cand": cand})
    out = {"seed": seed, "splits": splits, "trials": trials, "n_splits": int(org.filing.stats.get("context_splits", 0)),
           "crossings": [[int(a), int(b), float(o)] for a, b, o in org.crossing_log], "seconds": time.time() - t0}
    with open(out_path, "w") as f:
        json.dump(out, f)
    print(f"seed {seed}: {len(splits)} splits, {time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    main(int(sys.argv[1]), sys.argv[2])
