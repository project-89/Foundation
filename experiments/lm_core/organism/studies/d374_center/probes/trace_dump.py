"""DUMP variant (trace_dump.py): at learning presentation DUMP_AT, a deep copy of the substrate and the call's arguments
is pickled before every substrate run (PREFIX_callNN.pkl), for offline re-runs of the run where register 46 blew up.
Development trace (11.144): the moment one register took every race (k_base768_d6_107, learning presentation
42,871). A bit-identical replay of the knob.sh run, read-only hooks, recording from learning presentation START to
STOP and then stopping: every substrate run (steps, cue on/off, each register's mean excitability offset, each
register's power before and after, whether the state is finite, the active-set log), every competition's per-register
mean amplitude (what _winner reads), and the routed register and action.
usage: python3 trace_lock.py SEED DEPTH PREFIX EXTRA_JSON PER_COMBO START STOP"""
import json
import sys

import numpy as np

sys.path[:0] = ["/Users/parzival/workspace/foundation-organism/experiments/lm_core/organism/studies/d369_history"]
import history_world as hw  # noqa: E402

K = 8
ST = {"n": 0, "rec": False, "calls": [], "wins": [], "pres": []}


class Stop(Exception):
    pass


def hooked(make, start, stop):
    def make_organism(*args, **kwargs):
        org = make(*args, **kwargs)
        sub, body = org.substrate, org.body
        R, fh = body.registers, body.first_hidden
        per = (body.n_units - fh) // R
        ST.update(org=org, R=R, per=per, lit=float(getattr(sub, "lit_threshold", np.nan)))

        def power():
            h = sub.state[0, fh:]
            return (h.real ** 2 + h.imag ** 2).reshape(R, per).sum(axis=1)

        run0 = sub.run

        def run_h(steps, *a, **kw):
            if not ST["rec"]:
                return run0(steps, *a, **kw)
            off = kw.get("excitability_offset")
            offr = np.full(R, np.nan) if off is None else np.asarray(off, dtype=float)[fh:].reshape(R, per).mean(axis=1)
            cue_on = (a[0] if a else kw.get("cue")) is not None
            p0 = power()
            if ST["n"] == ST.get("dump_at", -1):
                import copy, pickle
                d = copy.deepcopy(sub)
                d.__dict__.pop("run", None)
                k = ST.setdefault("dumped", 0)
                with open(f"{ST['prefix']}_call{k:02d}.pkl", "wb") as fh_:
                    pickle.dump((d, int(steps), copy.deepcopy(a), copy.deepcopy(kw)), fh_)
                ST["dumped"] = k + 1
            out = run0(steps, *a, **kw)
            p1 = power()
            log = getattr(sub, "sparse_log", None)
            ST["calls"].append((ST["n"], int(steps), bool(cue_on), offr, p0, p1, bool(np.all(np.isfinite(sub.state))),
                                str(log)[:120]))
            return out

        sub.run = run_h
        win0 = org._winner

        def win_h(samples):
            w = win0(samples)
            if ST["rec"]:
                amp = np.abs(samples[..., fh:]).reshape(-1, R, per).mean(axis=(0, 2))
                ST["wins"].append((ST["n"], int(w), amp, bool(np.all(np.isfinite(samples)))))
            return w

        org._winner = win_h
        resp0 = org.respond

        def resp_h(cue, mask, learn=True, rng=None):
            if learn:
                ST["rec"] = start <= ST["n"] < stop
            r = resp0(cue, mask, learn=learn, rng=rng)
            if learn:
                if ST["rec"]:
                    ST["pres"].append((ST["n"], int(r.register), int(r.action)))
                ST["n"] += 1
                if ST["n"] >= stop:
                    raise Stop()
            return r

        org.respond = resp_h
        return org
    return make_organism


def main(seed, depth, prefix, extra, per_combo, start, stop):
    ST["prefix"], ST["dump_at"] = prefix, start
    hw.gate.make_organism = hooked(hw.gate.make_organism, start, stop)
    try:
        hw.main(seed, K, depth, prefix + ".json", per_combo, extra)
    except Stop:
        pass
    c, w = ST["calls"], ST["wins"]
    np.savez_compressed(prefix + ".npz",
                        call_n=np.array([x[0] for x in c]), call_steps=np.array([x[1] for x in c]),
                        call_cue=np.array([x[2] for x in c]), call_off=np.array([x[3] for x in c]),
                        call_p0=np.array([x[4] for x in c]), call_p1=np.array([x[5] for x in c]),
                        call_finite=np.array([x[6] for x in c]), call_log=np.array([x[7] for x in c]),
                        win_n=np.array([x[0] for x in w]), win_w=np.array([x[1] for x in w]),
                        win_amp=np.array([x[2] for x in w]), win_finite=np.array([x[3] for x in w]),
                        pres=np.array(ST["pres"]), lit=ST["lit"], start=start, stop=stop)
    org = ST["org"]
    m = 46
    units = org.body.first_hidden + m * ST["per"] + np.arange(ST["per"])
    np.save(prefix + "_C46.npy", np.array(org.body.C[np.ix_(units, units)]))
    print(f"saved {prefix}.npz: {len(c)} runs, {len(w)} competitions, presentations {start}-{ST['n']}", flush=True)


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], json.loads(sys.argv[4]), int(sys.argv[5]),
         int(sys.argv[6]), int(sys.argv[7]))
