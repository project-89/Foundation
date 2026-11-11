"""11.227: THE KEY'S STEP AT A TUNING WINDOW AND AT A LEARNING WRITE (a replay use; the hooks only read).
The same short learning pass as replay.py's (run_probe.main's training loop on a fresh unpickle of a saved organism,
stream [seed, 1225, 1]), with wrappers around the organism's own _tune (the tuning window) and _write (the learning
write). Each wrapper calls the method with the same arguments and returns its result. Around the call, and at the start
and end of every presentation, every hidden unit's key row and trace size is compared with a shadow copy; for every home
whose rows changed one event is recorded:
  kind   0 a tuning window, 1 a learning write, 2 anything else (a change found outside both)
  what the change did to the key, measured against the home's OWN cue (the cue it won most often in the saved run's
  training trace, as key_wear.py assigns it): the key's power along the cue and off it before and after, the step's
  off-cue power, its product with the off-cue part already there, and the step's shape.
r0 and r1 are the HOME's off-cue over along-cue power (all its units' mean) before and after the event.
Because the shadow is renewed at every comparison, a home's events add up exactly to its change over the pass.
usage: key_step.py RUN_DIR NAME SNAPSHOT_STUDIES OUT_PREFIX [PASS_PER_COMBO=16] [MIN_WINS=50]
writes OUT_PREFIX.hooked.npz and .hooked.json in replay.py's format (so `replay.py compare OUT_PREFIX` is the hook
control against `replay.py plain ... OUT_PREFIX`), and OUT_PREFIX.steps.npz (the events and the start and end tables)."""
import json
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import replay  # noqa: E402  (load, digest, COUNTERS, STREAM: the committed tool, unchanged)

EV_INT = ("pres", "kind", "home", "cue", "own", "winner", "rows", "accepted")
EV_FLT = ("n0", "n1", "a0", "o0", "a1", "o1", "d2", "cross", "gain", "quad",
          "ta0", "to0", "ia2", "io2", "tcross", "align", "span", "sizes", "hidden", "along_p", "cos12", "r0", "r1")


def own_cues(run_dir, name, registers, n_cues, min_wins):
    """key_wear.py's assignment: a home's own cue is the cue it won most often in the saved run's training trace."""
    p = np.asarray(np.load(f"{run_dir}/{name}.json.trace.npz", allow_pickle=True)["pres"])
    tab = np.zeros((registers, n_cues), int)
    np.add.at(tab, (p[:, 3], p[:, 2]), 1)
    own = np.full(registers, -1, int)
    ok = tab.sum(axis=1) >= min_wins
    own[ok] = tab[ok].argmax(axis=1)
    return own, tab


def span_bases(pats):
    """For each cue q: an orthonormal basis of the other cues' clean keys with cue q's own key removed."""
    n_cues, W = pats.shape
    out = []
    for q in range(n_cues):
        c = np.conj(pats[q])
        others = np.conj(np.delete(pats, q, axis=0)).T
        basis = others - np.outer(c, (np.conj(c) @ others) / W)
        qm, _ = np.linalg.qr(basis)
        out.append(qm)
    return out


def split(x, pat):
    """A key row (or a step) against a cue: its coefficient along the clean key c = conj(pat) / sqrt(W), and the rest."""
    W = pat.shape[0]
    alpha = (x @ pat) / np.sqrt(W)
    return alpha, x - alpha * np.conj(pat) / np.sqrt(W)


def measure(x0, x1, w0, w1, kind, pat, qm, mask, pn):
    """One unit's numbers for one event. x0, x1: its key row before and after; w0, w1: its trace size before and after;
    pat: the home's own clean cue; qm: the other cues' span; mask, pn: the presentation's shown senses and noisy
    pattern (None outside a presentation)."""
    out = dict.fromkeys(EV_FLT, np.nan)
    a0, off0 = split(x0, pat)
    a1, off1 = split(x1, pat)
    out.update(a0=abs(a0) ** 2, o0=np.linalg.norm(off0) ** 2, a1=abs(a1) ** 2, o1=np.linalg.norm(off1) ** 2)
    if kind == 0:   # the tuning window acts on the trace: trace = size x direction, and the window ADDS to it
        t0, t1 = w0 * x0 / np.linalg.norm(x0), w1 * x1 / np.linalg.norm(x1)
        step, (b0, boff0) = t1 - t0, split(t0, pat)
    else:           # a write adds to the key row itself
        step, (b0, boff0) = x1 - x0, (a0, off0)
    sa, soff = split(step, pat)
    s2 = np.linalg.norm(soff) ** 2
    cross = 2.0 * float(np.real(np.vdot(boff0, soff)))
    if kind == 0:
        out.update(ta0=abs(b0) ** 2, to0=np.linalg.norm(boff0) ** 2, ia2=abs(sa) ** 2, io2=s2, tcross=cross,
                   align=float(np.real(sa * np.conj(b0)) / max(abs(sa) * abs(b0), 1e-300)))
    else:
        out.update(d2=s2, cross=cross, gain=float(np.real(sa * np.conj(b0)) / max(abs(b0) ** 2, 1e-300)),
                   quad=float(np.imag(sa * np.conj(b0)) / max(abs(b0) ** 2, 1e-300)))
    if s2 > 0.0:
        out["span"] = float(np.linalg.norm(np.conj(qm).T @ soff) ** 2 / s2)
        z = soff * np.conj(b0 / max(abs(b0), 1e-300)) * pat          # each sense's step in the frame of the clean key
        out["sizes"] = float(np.sum(np.real(z) ** 2) / max(np.sum(np.abs(z) ** 2), 1e-300))
    full = float(np.linalg.norm(step) ** 2)
    if mask is not None and full > 0.0:
        out["hidden"] = float(np.sum(np.abs(step[~mask]) ** 2) / full)
        shown = float(np.sum(np.abs(step[mask]) ** 2))
        if shown > 0.0:
            out["along_p"] = float(abs(np.sum(step[mask] * pn[mask])) ** 2 / (shown * int(mask.sum())))
    return out, step


def table(ev, own, pats):
    """Every home with an own cue: its trace size in hearings and its key's power along and off its cue (units' mean)."""
    body, rows = ev.body, []
    for h in np.flatnonzero(own >= 0):
        x = body.C[np.ix_(body.register_units(int(h)), np.arange(body.width))]
        parts = [split(xu, pats[own[h]]) for xu in x]
        rows.append((int(h), int(own[h]), float(ev.filing.effective_count(int(h))),
                     float(np.mean([abs(a) ** 2 for a, _ in parts])),
                     float(np.mean([np.linalg.norm(o) ** 2 for _, o in parts])),
                     float(np.mean([np.linalg.norm(o) ** 2 / abs(a) ** 2 for a, o in parts])),
                     int(ev.filing.in_use[int(h)])))
    return np.asarray(rows, float)


def attach(ev, own, pats, bases, events, cur):
    """READ-ONLY wrappers around _tune and _write, and the comparison with the shadow copy."""
    body, filing = ev.body, ev.filing
    fh, W, R = body.first_hidden, body.width, body.registers
    per = (body.n_units - fh) // R
    tune, write = ev._tune, ev._write                         # the class's methods, bound
    sh = {"K": body.C[fh:, :W].copy(), "w": body.key_weight.copy()}

    def sync(kind):
        K, wt = body.C[fh:, :W], body.key_weight
        changed = (K != sh["K"]).any(axis=1) | (wt != sh["w"])
        if not changed.any():
            return
        for h in np.unique(np.flatnonzero(changed) // per):
            h, sl = int(h), slice(int(h) * per, (int(h) + 1) * per)
            rows = np.flatnonzero(changed[sl])
            n0 = float(filing.effective_count(h, key_weight=sh["w"]))
            n1 = float(filing.effective_count(h))
            cr = getattr(ev, "current_register", None)
            ints = (cur["pres"], kind, h, cur["cue"], int(own[h]), int(cr is not None and h == int(cr)), len(rows),
                    int(bool(getattr(ev, "last_search_accepted", False))))
            vals, steps = dict.fromkeys(EV_FLT, np.nan), []
            if own[h] >= 0:
                per_unit = []
                for u in rows:
                    m, step = measure(sh["K"][sl][u], K[sl][u], float(sh["w"][sl][u]), float(wt[sl][u]), kind,
                                      pats[own[h]], bases[own[h]], cur["mask"], cur["pn"])
                    per_unit.append(m)
                    steps.append(step)
                with np.errstate(all="ignore"):
                    vals = {k: float(np.nanmean([m[k] for m in per_unit])) if np.isfinite([m[k] for m in per_unit]).any()
                            else np.nan for k in EV_FLT}
                if len(steps) == 2 and min(np.linalg.norm(s) for s in steps) > 0.0:
                    vals["cos12"] = float(abs(np.vdot(steps[0], steps[1]))
                                          / (np.linalg.norm(steps[0]) * np.linalg.norm(steps[1])))
            vals["n0"], vals["n1"] = n0, n1
            if own[h] >= 0:   # the HOME's r before and after, over all its units (as table() has it): these telescope
                for key, block in (("r0", sh["K"][sl]), ("r1", K[sl])):
                    parts = [split(xu, pats[own[h]]) for xu in block]
                    vals[key] = float(np.mean([np.linalg.norm(o) ** 2 / abs(al) ** 2 for al, o in parts]))
            events["i"].append(ints)
            events["f"].append(tuple(vals[k] for k in EV_FLT))
        sh["K"], sh["w"] = K.copy(), wt.copy()

    def hooked_tune(winner):
        sync(2)
        out = tune(winner)
        sync(0)
        return out

    def hooked_write(register, change):
        sync(2)
        out = write(register, change)
        sync(1)
        return out

    ev._tune, ev._write = hooked_tune, hooked_write
    return sync


def main():
    run_dir, name, studies, out = sys.argv[1:5]
    per_combo = int(sys.argv[5]) if len(sys.argv) > 5 else 16
    min_wins = int(sys.argv[6]) if len(sys.argv) > 6 else 50
    t0 = time.time()
    rp, r, world, fillers, ev = replay.load(run_dir, name, studies)
    from lm_core.organism import keys
    seed, K, depth = int(r["seed"]), int(r["K"]), int(r["depth"])
    contexts, targets = list(range(K)), list(range(K, K + 2))
    combos = [(c, t) for c in contexts for t in targets]
    pats = np.exp(1j * np.asarray(world.cue_codes))
    own, tab = own_cues(run_dir, name, ev.body.registers, pats.shape[0], min_wins)
    bases = span_bases(pats)
    start, table0 = replay.digest(ev), table(ev, own, pats)
    events, cur = {"i": [], "f": []}, {"pres": -1, "cue": -1, "mask": None, "pn": None}
    sync = attach(ev, own, pats, bases, events, cur)
    pres = []

    def present(trial, pos, cue, is_rewarded):
        noisy, mask = world.present(cue, rng, 1)
        cur.update(pres=len(pres), cue=int(cue), mask=np.ravel(mask[0]).astype(bool),
                   pn=keys.cue_pattern(np.ravel(noisy[0]), np.ravel(mask[0]).astype(bool)))
        sync(2)
        action, rewarded = ev.learn_from_reward(noisy[0], mask[0], is_rewarded)[:2]
        sync(2)
        pres.append((trial, pos, cue, int(action), int(rewarded), int(bool(ev.last_search_accepted)))
                    + tuple(int(ev.filing.stats.get(k, 0)) for k in replay.COUNTERS))

    # replay.py's pass (run_probe.main's training loop), line for line, with the same stated stream
    rng = np.random.default_rng([seed, replay.STREAM, 1])
    order = [combo for combo in combos for _ in range(per_combo)]
    rng.shuffle(order)
    for i, (c, t) in enumerate(order):
        ev.oracle_class = None
        present(i, 0, c, lambda a, c=c: world.reward(c, a))
        for j, f in enumerate(fillers):
            present(i, 1 + j, f, lambda a, f=f: world.reward(f, a))
        ev.oracle_class = c % 4
        present(i, depth, t, lambda a, c=c, t=t: world.reward_after(c, t, a))
        if (i + 1) % 32 == 0:
            print(f"{name}: {i + 1} of {len(order)} trials, {len(events['i'])} events ({time.time() - t0:.0f}s)",
                  flush=True)
    for k in ("_tune", "_write"):
        ev.__dict__.pop(k, None)
    table1 = table(ev, own, pats)
    np.savez_compressed(f"{out}.hooked.npz", pres=np.asarray(pres, int), counters=np.asarray(replay.COUNTERS))
    json.dump({"name": name, "mode": "hooked", "tool": "key_step", "per_combo": per_combo, "trials": len(order),
               "presentations": len(pres), "stream": [seed, replay.STREAM, 1], "start": start,
               "end": replay.digest(ev), "seconds": time.time() - t0}, open(f"{out}.hooked.json", "w"), indent=1)
    np.savez_compressed(f"{out}.steps.npz", ints=np.asarray(events["i"], int).reshape(-1, len(EV_INT)),
                        floats=np.asarray(events["f"], float).reshape(-1, len(EV_FLT)),
                        int_names=np.asarray(EV_INT), float_names=np.asarray(EV_FLT), start=table0, end=table1,
                        table_names=np.asarray(("home", "own", "n", "along", "off", "r", "in_use")),
                        own=own, wins=tab, K=K, depth=depth, seed=seed, fillers=np.asarray(r["fillers"], int),
                        pres=np.asarray(pres, int))
    print(f"{name}: key-step pass done, {len(pres)} presentations, {len(events['i'])} events "
          f"({time.time() - t0:.0f}s)", flush=True)


if __name__ == "__main__":
    main()
