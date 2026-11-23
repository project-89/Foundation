"""11.357 (a development probe, not an instrument of a registered test): the depth law's probe, imported and run
unchanged, STOPPED after START_N training sequences, with a passive record of every item on the way. Nothing of the
organism is touched: arrays are read and copied, no random number is drawn, no method of the organism's is replaced
by anything but a wrapper that calls it and then reads.
For every item: sequence, position, cue, the routed home, the answer's reward, how often the organism was asked to
respond, the write gate's value for the routed home, the homes lit at the recall's end and at the item's end (power,
phase of the summed units), the routed home's six bells at the item's onset and at its end.
For context items (position 0) also, after every run of the dynamics inside the item: the steps run, and power and
phase of the routed home and of the watched homes (START_WATCH).
usage (cwd: studies/d388_vocab): run_start.py SEED K DEPTH OUT.json PER_COMBO EXTRA_JSON
env START_N (default 384): sequences; START_WATCH (default ""): homes, comma separated. The record goes to
OUT.json.start.pkl (a list of dicts); no OUT.json is written, since the life is stopped."""
import os
import pickle
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "d1213_law"))
import run_probe as rp  # noqa: E402

N = int(os.environ.get("START_N", "384"))
WATCH = [int(x) for x in os.environ.get("START_WATCH", "").split(",") if x.strip()]
ROWS = []
_attach = rp.attach_hooks


class Stopped(Exception):
    """The probe's own end: START_N sequences are done."""


def attach_hooks(org, world, depth, n_train, rec):
    _attach(org, world, depth, n_train, rec)
    sub, body = org.substrate, org.body
    first, per, R = body.first_hidden, len(body.register_units(0)), body.registers
    codes, L = np.asarray(world.cue_codes), depth + 1
    st = {"n": 0, "cur": None}
    inner_respond, inner_learn, inner_run = org.respond, org.learn_from_reward, sub.run

    def homes():
        w = np.asarray(sub.state[0, first:]).reshape(-1, per)
        return w, (np.abs(w) ** 2).sum(axis=1)

    def lit_now():
        w, power = homes()
        return [(int(m), float(power[m]), float(np.angle(w[m].sum()))) for m in np.flatnonzero(power > sub.lit_threshold)]

    def bells(m):
        return np.array(np.asarray(sub.bank_state[0]).reshape(-1, R)[:, m])

    def run(steps, *a, **kw):
        out = inner_run(steps, *a, **kw)
        cur = st["cur"]
        if cur is not None and cur["pos"] == 0:
            w, power = homes()
            watch = ([cur["home"]] if cur.get("home") is not None else []) + WATCH
            cur["runs"].append((int(steps), [(int(m), float(power[m]), float(np.angle(w[m].sum()))) for m in watch]))
        return out

    def respond(cue, mask, *a, **kw):
        cur = st["cur"]
        if cur is not None and cur["responds"] == 0:
            cur["bank_onset_all"] = np.array(sub.bank_state[0])
        r = inner_respond(cue, mask, *a, **kw)
        if cur is not None:
            cur["responds"] += 1
            if cur["responds"] == 1:
                h = int(r.register)
                cur["home"], cur["lit_recall"] = h, lit_now()
                res = getattr(sub, "bank_resource", None)
                cur["gate"] = None if res is None else float(np.asarray(res)[h])
                cur["bells_onset"] = cur.pop("bank_onset_all").reshape(-1, R)[:, h].copy()
        return r

    def learn_from_reward(cue, mask, is_rewarded):
        trial, pos = divmod(st["n"], L)
        cur = st["cur"] = {"trial": trial, "pos": pos, "cue": rp.cue_index(codes, cue, mask), "responds": 0, "home": None,
                           "runs": [], "elapsed": float(sub.elapsed)}
        out = inner_learn(cue, mask, is_rewarded)
        cur.pop("bank_onset_all", None)
        cur["rewarded"] = int(out[1])
        cur["lit_end"] = lit_now()
        if cur["home"] is not None:
            cur["bells_end"] = bells(cur["home"])
        cur["watch_end"] = {m: bells(m) for m in WATCH}
        cur["homes_in_use"] = int(org.filing.in_use.sum())
        if pos != 0:
            cur.pop("runs")
        ROWS.append(cur)
        st["cur"] = None
        st["n"] += 1
        if st["n"] >= N * L:
            raise Stopped
        return out

    org.respond, org.learn_from_reward, sub.run = respond, learn_from_reward, run


rp.attach_hooks = attach_hooks

if __name__ == "__main__":
    try:
        rp.main()
    except Stopped:
        print(f"stopped after {N} sequences, {len(ROWS)} items", flush=True)
    finally:
        with open(sys.argv[4] + ".start.pkl", "wb") as f:
            pickle.dump({"asked": N, "watch": WATCH, "rows": ROWS}, f)
