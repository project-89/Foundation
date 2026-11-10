"""famlaw birth trace (development, no line; data for the family-growth law). Replays one 11.215 ladder run (the
vocabulary world; history_world.main's training loop line for line, as studies/d1213_law/run_probe.py runs it, without
its checkpoints, which never touch the trained organism) for its first STOP training trials, with read-only hooks.

Recorded:
  every training presentation: (trial, position, cue, the race's winner), for the identity check against the original
     run's trace (its "pres" rows; check_identity.py);
  every training target presentation: the context, target, winner, the action produced and the reward; the counters'
     changes during the presentation; the slots taken into use during it (births); and, at its onset (after the race,
     before the learning), every slot's state: in use, family member (key match at or above its acceptance bar for this
     cue), confidence, row match (_gain_match), reward recency (_reward_recent), answer (the action with the largest
     share of the slot's mouth-coupling power over the four action codes, as _family_credit reads it) and that share.
Writes OUT.npz (rewritten every 128 trials, so a partial run is readable). Named run_probe.py so the shared worker cap
counts it.
usage (from the snapshot's studies/d388_vocab):
    python3 PATH/run_probe.py SEED K DEPTH OUT.npz PER_COMBO EXTRA_JSON STOP
"""
import json
import os
import sys
import time

import numpy as np

STUDIES = os.path.abspath(os.path.join(os.getcwd(), ".."))
sys.path[:0] = [os.path.join(STUDIES, "d388_vocab"), os.path.join(STUDIES, "d369_history"),
                os.path.join(STUDIES, "d378_long")]
import history_world_vocab  # noqa: E402,F401  (installs the vocabulary world in history_world)
import history_world as hw  # noqa: E402
from lm_core.organism import gate, keys  # noqa: E402

COUNTERS = ("born_race", "born_novelty", "born_recruit", "born_split", "sibling_failures", "sibling_new",
            "sibling_existing", "sibling_none", "recruits_new", "recruits_existing", "recruit_none",
            "context_depressions", "family_up", "family_down", "family_fail", "family_unsure", "no_accept")


def cue_index(codes, cue, mask):
    c, m = np.ravel(cue), np.ravel(mask).astype(bool)
    return int(np.argmax(np.abs((np.exp(1j * (c[None, :] - codes)) * m[None, :]).sum(1))))


def attach(org, world, depth, rec):
    codes = np.asarray(world.cue_codes)
    L = depth + 1
    st = {"n": 0, "ctx": -1, "row": None}
    _respond, _learn = org.respond, org.learn_from_reward
    acodes = np.exp(1j * np.asarray(org.action_codes, dtype=float))
    acodes = acodes / np.linalg.norm(acodes, axis=1, keepdims=True)
    body = org.body
    R = body.registers
    units = np.concatenate([np.asarray(body.register_units(m)) for m in range(R)])
    per = len(body.register_units(0))

    def onset_state(cue, mask):
        f = org.filing
        in_use = np.asarray(f.in_use, bool).copy()
        conf = np.zeros(R) if f.confidence is None else np.asarray(f.confidence, float).copy()
        gm = getattr(org, "_gain_match", None)
        match = np.full(R, np.nan) if gm is None else np.asarray(gm, float).copy()
        k = keys.all_key_matches(body.C, body, keys.cue_pattern(np.ravel(cue), np.ravel(mask).astype(bool)))
        member = np.array([bool(in_use[m]) and k[m] >= f.acceptance_bar(int(m)) for m in range(R)])
        recent = np.array([bool(in_use[m]) and bool(org._reward_recent(int(m))) for m in range(R)])
        A = body.C[np.ix_(np.asarray(org._mouth_units), units)]
        p = (np.abs(acodes.conj() @ A) ** 2).reshape(len(acodes), R, per).sum(axis=2)
        tot = p.sum(axis=0)
        ans = np.where(tot > 0, p.argmax(axis=0), -1)
        share = np.where(tot > 0, p.max(axis=0) / np.where(tot > 0, tot, 1.0), 0.0)
        return in_use, conf, match, member, recent, ans, share, np.asarray(k, float)

    def respond(cue, mask, *a, **kw):
        n = st["n"]
        st["n"] += 1
        trial, pos = divmod(n, L)
        q = cue_index(codes, cue, mask)
        r = _respond(cue, mask, *a, **kw)
        rec["pres"].append((trial, pos, q, int(r.register)))
        if pos == 0:
            st["ctx"] = q
        if pos == depth:
            st["row"] = {"trial": trial, "ctx": st["ctx"], "tgt": q, "winner": int(r.register),
                         "action": int(r.action), "state": onset_state(cue, mask)}
        return r

    def learn_from_reward(cue, mask, is_rewarded):
        trial, pos = divmod(st["n"], L)
        if pos != depth:
            return _learn(cue, mask, is_rewarded)
        f = org.filing
        before = {c: f.stats.get(c, 0) for c in COUNTERS}
        use0 = np.asarray(f.in_use, bool).copy()
        out = _learn(cue, mask, is_rewarded)
        row = st["row"]
        st["row"] = None
        if row is None or row["trial"] != trial:
            raise RuntimeError(f"target row out of step at trial {trial}")
        row["rewarded"] = int(out[1])
        row["action_out"] = int(out[0])
        row["d"] = [f.stats.get(c, 0) - before[c] for c in COUNTERS]
        row["born"] = np.flatnonzero(np.asarray(f.in_use, bool) & ~use0).tolist()
        rec["tgt"].append(row)
        return out

    org.respond, org.learn_from_reward = respond, learn_from_reward


def save(path, rec, meta, want):
    rows = rec["tgt"]
    n = len(rows)
    born = np.full((n, 4), -1, np.int32)
    for i, r in enumerate(rows):
        b = r["born"][:4]
        born[i, :len(b)] = b
    st = [np.stack([r["state"][j] for r in rows]) if n else np.zeros(0) for j in range(8)]
    np.savez_compressed(
        path + ".tmp.npz",
        pres=np.array(rec["pres"], np.int32),
        tgt=np.array([[r["trial"], r["ctx"], r["tgt"], r["winner"], r["action"], r["rewarded"], r["action_out"]]
                      for r in rows], np.int32).reshape(-1, 7),
        d=np.array([r["d"] for r in rows], np.int32).reshape(-1, len(COUNTERS)),
        counters=np.array(COUNTERS), born=born,
        in_use=st[0].astype(bool), conf=st[1].astype(np.float32), match=st[2].astype(np.float32),
        member=st[3].astype(bool), recent=st[4].astype(bool), ans=st[5].astype(np.int8),
        share=st[6].astype(np.float32), keymatch=st[7].astype(np.float32),
        want=want, meta=np.array(meta, np.int64))
    os.replace(path + ".tmp.npz", path)


def main():
    seed, K, depth, out_path, per_combo = (int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4],
                                           int(sys.argv[5]))
    extra_in = json.loads(sys.argv[6])
    stop = int(sys.argv[7])
    T = 2
    rec = {"pres": [], "tgt": []}
    contexts, targets = list(range(K)), list(range(K, K + T))
    combos = [(c, t) for c in contexts for t in targets]
    _make = gate.make_organism

    def make(config, world, s, tag):
        org = _make(config, world, s, tag)
        attach(org, world, depth, rec)
        return org

    gate.make_organism = make
    # history_world.main's set-up and training loop, line for line (as d1213_law/run_probe.py), to trial STOP.
    world, fillers = hw.make_history_world(seed, K, depth, T, width=64)
    extra = dict(extra_in)
    noise_tag = int(extra.pop("noise_tag", 0))
    org = gate.make_organism(dict(hw.CORE, **extra), world, seed, noise_tag)
    rng = np.random.default_rng([seed, 326])
    order = [combo for combo in combos for _ in range(per_combo)]
    rng.shuffle(order)
    want = np.array([[world.context_rule.get((c, t), world.rule[t]) for t in targets] for c in contexts], np.int32)
    meta = [seed, K, depth, per_combo, noise_tag, stop, org.body.registers]
    t0 = time.time()
    for i, (c, t) in enumerate(order):
        if i >= stop:
            break
        org.oracle_class = None
        noisy, mask = world.present(c, rng, 1)
        org.learn_from_reward(noisy[0], mask[0], lambda a, c=c: world.reward(c, a))
        for f in fillers:
            noisy, mask = world.present(f, rng, 1)
            org.learn_from_reward(noisy[0], mask[0], lambda a, f=f: world.reward(f, a))
        org.oracle_class = c % 4
        noisy, mask = world.present(t, rng, 1)
        org.learn_from_reward(noisy[0], mask[0], lambda a, c=c, t=t: world.reward_after(c, t, a))
        if (i + 1) % 128 == 0:
            save(out_path, rec, meta, want)
            print(f"{time.strftime('%T')} trial {i + 1} ({time.time() - t0:.0f} s) in use "
                  f"{int(np.asarray(org.filing.in_use).sum())}", flush=True)
    save(out_path, rec, meta, want)
    print(f"{time.strftime('%T')} done: {len(rec['tgt'])} target presentations, {time.time() - t0:.0f} s", flush=True)


if __name__ == "__main__":
    main()
