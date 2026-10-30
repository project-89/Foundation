"""
VALIDATION: kernel.py is the organism's physics
===============================================

The test. Build a real organism with gate.make_organism (the d369 organism: d326's CORE + d369's BASE + d367's chosen
options, 64 registers, a 384-bell slots bank, context_mode "gain"), let it learn for a while (active-set runs, as every
experiment runs), then switch it to the plain path (every register simulated, the dense step loop) and run whole
presentations: learning trials (gap, race, tuning window with the Hebbian trace, recall, the two learning windows with
the frozen field and the held bank) and evaluations (gap, race, recall).

While it runs, dynamics.STEP_LOOPS["exact"] is wrapped (nothing in the organism's files changes): every call of the
numba step loop _steps is recorded with copies of all its arguments (state, blocks, switches, AND the noise arrays it
consumes) and of its results. Then kernel.py replays the same sequence of calls: from the first call's starting state,
CONTINUOUSLY (its own state carries from chunk to chunk and from run to run; it is never re-synchronized with the
reference), each run's blocks built from what _steps received (net_from_steps_args), fed the same noise numbers.
After every chunk the two states are compared: units and bells.

Three replays:
  A  float64 on the CPU, the d369 organism (gain mode: the held input gain is inside the keys; feedforward inhibition,
     the slots bank, the Hebbian trace, the frozen field, the held bank, the mouth nudge, the mouth's transient
     coupling when it fires): the max |difference| over the whole sequence;
  B  float64 on the CPU, a drive-mode organism (d326's CORE: context_weight 5, context_mode "drive"), so the context
     columns (hidden <- other slots' bells through context_read, relative to bank_mean) are in the step loop;
  C  float32 on MPS, the same sequence as A: the divergence from float64 over time, and whether the lit register at
     the end of every race (the search's winner: the largest mean amplitude over the race's recorded samples) and the
     action read at the end of every recall are the same.
And D: the active-set path (ORGANISM_SPARSE=reduced), every step-loop call replayed from its own captured start (the
organism changes the state between pieces: quiet registers set to fixed points, bells advanced in closed form), so
the subsets and the quiet registers' mean field E on the senses are checked too.

usage: python3 -m lm_core.organism.scale.validate [OUT.json]     (from experiments/; one CPU thread)
"""
from __future__ import annotations

import inspect
import json
import os
import sys
import time

for _v in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "NUMBA_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np                                          # noqa: E402
import torch                                                # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
EXPERIMENTS = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
if EXPERIMENTS not in sys.path:
    sys.path.insert(0, EXPERIMENTS)

from lm_core.organism import dynamics, gate                  # noqa: E402
from lm_core.organism.body import read_mouth                 # noqa: E402
from lm_core.organism.worlds import make_context_world_k     # noqa: E402
from lm_core.organism.scale import kernel as K               # noqa: E402

torch.set_num_threads(1)

STUDIES = os.path.join(HERE, "..", "studies")
D369_BASE = {"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit",
             "split_recency": "unit", "split_records": False, "split_inherit": False, "merge": False}


def _core():
    sys.path.insert(0, os.path.join(STUDIES, "d326_context_scale"))
    try:
        from context_world_k import CORE                     # d326's organism core (the Gate's organism + bank)
    finally:
        sys.path.pop(0)
    return dict(CORE)


def d369_config():
    extra = json.load(open(os.path.join(STUDIES, "d368_fresh", "decision_d367.json")))["extra"]
    return dict(_core(), **D369_BASE, **extra, registers=64, bank=384)


def drive_config():
    return dict(_core(), context_learning="eligibility", registers=64, bank=384)   # context_mode "drive" (default)


def grow_and_learn(config, seed, pairs, K_ctx=8, T=2):
    """The organism of `config` in d326's K-context world, after `pairs` (context, target) learning pairs in the
    study's order (context_world_k.main), with active-set runs."""
    world = make_context_world_k(seed, K_ctx, T, width=64)
    org = gate.make_organism(config, world, seed, 0)
    # learning runs as every experiment runs (ORGANISM_SPARSE=reduced), set on the substrate (the environment variable is
    # read when dynamics is imported, which importing this package already did)
    org.substrate.sparse, org.substrate.sparse_noise = True, "reduced"
    rng = np.random.default_rng([seed, 326])
    combos = [(c, t) for c in range(K_ctx) for t in range(K_ctx, K_ctx + T)]
    order = [combos[i % len(combos)] for i in range(pairs)]
    rng.shuffle(order)
    for c, t in order:
        org.oracle_class = None
        noisy, mask = world.present(c, rng, 1)
        org.learn_from_reward(noisy[0], mask[0], lambda a, c=c: world.reward(c, a))
        org.oracle_class = c % 4
        noisy, mask = world.present(t, rng, 1)
        org.learn_from_reward(noisy[0], mask[0], lambda a, c=c, t=t: world.reward_after(c, t, a))
    return org, world, rng


# =====================================================================================================================
# Capturing the step loop's calls
# =====================================================================================================================
STEPS_SIG = inspect.signature(dynamics._steps.py_func)
OUTPUTS = ("state", "bank_state", "records", "key_weight", "hidden_from_sensory", "bank_resource", "tuned")


class Capture:
    """Wraps the exact step loop. Every call: copies of all arguments before, of the moving ones after."""

    def __init__(self):
        self.calls = []
        self.real = dynamics.STEP_LOOPS["exact"]
        self._last_state = None

    def __enter__(self):
        dynamics.STEP_LOOPS["exact"] = self
        return self

    def __exit__(self, *exc):
        dynamics.STEP_LOOPS["exact"] = self.real

    def __call__(self, *args, **kwargs):
        bound = STEPS_SIG.bind(*args, **kwargs)
        bound.apply_defaults()
        a = dict(bound.arguments)
        before = {k: (v.copy() if isinstance(v, np.ndarray) else v) for k, v in a.items()}
        same_run = a["state"] is self._last_state           # the next chunk of the same _run (same array object)
        self._last_state = a["state"]
        n = self.real(*args, **kwargs)
        after = {k: a[k].copy() for k in OUTPUTS if isinstance(a.get(k), np.ndarray)}
        self.calls.append({"before": before, "after": after, "n_recorded": int(n), "continues": same_run})
        return n


# =====================================================================================================================
# Replaying
# =====================================================================================================================
def _maxdiff(x, y):
    return float(np.max(np.abs(x - y))) if x is not None and x.size else 0.0


def replay_states(calls, device, dtype, continuous=True):
    """Replay captured calls with kernel.py. continuous: one trajectory throughout (the kernel's own units and bells carry
    over from chunk to chunk and run to run, never re-synchronized with the reference); otherwise every call starts
    from its own captured state. Returns (per call: (records, units, bells, net), seconds)."""
    out = []
    st = net = None
    t0 = time.time()
    for c in calls:
        a = c["before"]
        if not c["continues"] or not continuous:
            net, st_i = K.net_from_steps_args(a, device, dtype)
            if st is None or not continuous:
                st = st_i
            else:
                st.resource, st.tuned = st_i.resource, st_i.tuned      # the run's own (not a trajectory variable)
        recs = []
        on_record = None
        if net.record_every:
            on_record = (lambda s, k, recs=recs: recs.append(s.ur.cpu().double().numpy()
                                                             + 1j * s.ui.cpu().double().numpy()))
        K.Kernel(net).run(st, a["noise"].shape[0], noise=a["noise"], bank_noise=a["bank_noise"] if a["use_bank"] else None,
                          steps_before=int(a["steps_before"]), on_record=on_record)
        u, z = st.numpy()
        kw = net.key_weight.cpu().double().numpy() if net.plasticity > 0.0 else None
        kc = net.key_cat.cpu().double().numpy() if (net.plasticity > 0.0 and net.key_cat is not None) else None
        out.append({"records": recs, "units": u, "bells": z, "key_weight": kw,
                    "keys": None if kc is None else kc[:, :net.W] + 1j * kc[:, net.W:]})
    K._sync(device)
    return out, time.time() - t0


def compare(calls, mine):
    """Per call: max |kernel - _steps| for the units, the bells, the records, and (plastic runs) the keys."""
    rows = []
    for i, (c, m) in enumerate(zip(calls, mine)):
        a = c["before"]
        ref_u = c["after"]["state"]
        ref_z = c["after"].get("bank_state") if a["use_bank"] else None
        row = {"call": i, "steps": int(a["noise"].shape[0]), "new_run": not c["continues"],
               "units": _maxdiff(m["units"], ref_u),
               "bells": _maxdiff(m["bells"], ref_z) if ref_z is not None and m["bells"] is not None else 0.0,
               "units_scale": float(np.max(np.abs(ref_u))),
               "bells_scale": float(np.max(np.abs(ref_z))) if ref_z is not None else 0.0,
               "plastic": float(a["plasticity"]) > 0.0, "frozen": bool(a["field_is_frozen"]),
               "hold": bool(a["bank_hold"]), "context": bool(a["use_context"]),
               "E": bool(a["use_sensory_from_sensory"]), "mouth": bool(a["use_mouth_from_hidden"]),
               "keys": bool(a["use_hidden_from_sensory"]), "ff": float(a["feedforward_gain"]) > 0.0,
               "registers": int(a["within_register"].shape[0])}
        if m["key_weight"] is not None:
            row["key_weight"] = _maxdiff(m["key_weight"], c["after"]["key_weight"])
            row["keys_diff"] = _maxdiff(m["keys"], c["after"]["hidden_from_sensory"])
        n_rec = c["n_recorded"] - int(a["n_recorded"])
        if n_rec > 0:
            ref_rec = c["after"]["records"][int(a["n_recorded"]):c["n_recorded"]]
            row["records"] = _maxdiff(np.array(m["records"]), ref_rec)
            row["n_records"] = int(n_rec)
        rows.append(row)
    return rows


def run_presentations(org, world, rng, n_learn=1, n_eval=2, eval_seed=7, max_learn=8):
    """At least n_learn learning trials, continued (up to max_learn) until one is rewarded, so that the learning
    rule's two measurement windows (the frozen inhibition field, the held bank, the nudged mouth) are in the sequence;
    then n_eval evaluations (learning off, their own noise streams). Returns the list of (kind, register, action,
    rewarded)."""
    out = []
    K_ctx = 8
    rewarded_any = False
    j = 0
    while j < n_learn or (not rewarded_any and j < max_learn):
        c = j % K_ctx                                          # a context cue: one fixed rewarded action
        noisy, mask = world.present(c, rng, 1)
        action, rewarded = org.learn_from_reward(noisy[0], mask[0], lambda a, c=c: world.reward(c, a))
        out.append(("learn", int(org.current_register), int(action), bool(rewarded)))
        rewarded_any |= bool(rewarded)
        j += 1
    for j in range(n_eval):
        cue = (3 * j) % (K_ctx + 2)
        noisy, mask = world.present(cue, rng, 1)
        r = org.respond(noisy[0], mask[0], learn=False, rng=np.random.default_rng([eval_seed, j]))
        out.append(("eval", int(r.register), int(r.action), None))
    return out


def capture_plain(org, world, rng, n_learn, n_eval):
    before = org.substrate.sparse
    org.substrate.sparse = False                             # the plain path: every register, the dense step loop
    with Capture() as cap:
        t0 = time.time()
        outcomes = run_presentations(org, world, rng, n_learn, n_eval)
        seconds = time.time() - t0
    org.substrate.sparse = before
    return cap.calls, outcomes, seconds


def summarize(rows):
    steps = sum(r["steps"] for r in rows)
    keys = ("units", "bells", "records", "key_weight", "keys_diff")
    out = {"calls": len(rows), "steps": steps}
    for k in keys:
        vals = [r[k] for r in rows if k in r]
        if vals:
            out[f"max_{k}"] = max(vals)
    out["final_units"] = rows[-1]["units"]
    out["final_bells"] = rows[-1]["bells"]
    out["switches_seen"] = {k: sum(int(r[k]) for r in rows) for k in
                            ("plastic", "frozen", "hold", "context", "E", "mouth", "keys", "ff")}
    return out


# =====================================================================================================================
# The float32 (MPS) replay: divergence over time, the lit register at each race's end, the action at each read
# =====================================================================================================================
def run_ends(calls):
    """The index of the last chunk of every run (the step loop's calls grouped by run)."""
    return [i for i in range(len(calls)) if i + 1 == len(calls) or not calls[i + 1]["continues"]]


def winners_and_reads(calls, per_call, W, P, action_codes):
    """For every run that records (the race's and the recall's recorded ends, one sample every 4 steps): the register
    with the largest mean amplitude over the run's records (the search's _winner rule), and the action read from the
    mouth at the run's end (read_mouth). per_call: per call, (records list, final units)."""
    out = []
    ends = set(run_ends(calls))
    run_recs = []
    for i, c in enumerate(calls):
        recs, final = per_call[i]
        run_recs.extend(recs)
        if i in ends:
            if run_recs:
                amp = np.abs(np.array(run_recs)[:, 0, 2 * W:]).reshape(len(run_recs), -1, P).mean(axis=(0, 2))
                out.append({"call": i, "winner": int(np.argmax(amp)),
                            "action": int(read_mouth(final[:, W:2 * W], action_codes)[0]),
                            "mouth": bool(c["before"]["use_mouth_from_hidden"])})
            run_recs = []
    return out


def main(out_path=None):
    report = {}
    t_all = time.time()
    # ---- A: the d369 organism -------------------------------------------------------------------------------------
    t0 = time.time()
    org, world, rng = grow_and_learn(d369_config(), seed=105, pairs=48)
    learned_s = time.time() - t0
    in_use = int(org.filing.in_use.sum())
    answered = int(np.sum(np.any(org.body.C[64:128, 128:] != 0, axis=0)))
    calls, outcomes, ref_s = capture_plain(org, world, rng, n_learn=2, n_eval=2)
    steps = sum(c["before"]["noise"].shape[0] for c in calls)
    print(f"A: learned 48 pairs in {learned_s:.1f}s ({in_use} slots in use, {answered} answered hidden units); "
          f"captured {len(calls)} step-loop calls, {steps} steps, numba plain path {ref_s:.2f}s; outcomes {outcomes}",
          flush=True)
    gains = org.substrate.input_gain
    mine64, secs = replay_states(calls, torch.device("cpu"), torch.float64)
    rows = compare(calls, mine64)
    sA = summarize(rows)
    sA.update({"torch_cpu_seconds": secs, "numba_seconds_incl_organism": ref_s, "outcomes": outcomes,
               "slots_in_use": in_use, "answered_units": answered,
               "input_gain_range": [float(np.min(gains)), float(np.max(gains))] if gains is not None else None})
    report["A_d369_float64"] = sA
    report["A_rows"] = rows
    print("A float64:", {k: v for k, v in sA.items() if k != "outcomes"}, flush=True)

    # ---- C: float32 on MPS, the same sequence ----------------------------------------------------------------------
    if torch.backends.mps.is_available():
        mine32, s32 = replay_states(calls, torch.device("mps"), torch.float32)
        W, P = 64, 2
        steps_so_far, rowsC = 0, []
        for i, c in enumerate(calls):
            steps_so_far += int(c["before"]["noise"].shape[0])
            rowsC.append({"step": steps_so_far, "units": _maxdiff(mine32[i]["units"], mine64[i]["units"]),
                          "bells": _maxdiff(mine32[i]["bells"], mine64[i]["bells"])
                          if mine64[i]["bells"] is not None else 0.0,
                          "units_vs_numba": _maxdiff(mine32[i]["units"], c["after"]["state"])})
        pick = lambda mine: [(m["records"], m["units"]) for m in mine]
        ref = [(list(c["after"]["records"][int(c["before"]["n_recorded"]):c["n_recorded"]]), c["after"]["state"])
               for c in calls]
        w64 = winners_and_reads(calls, pick(mine64), W, P, org.action_codes)
        w32 = winners_and_reads(calls, pick(mine32), W, P, org.action_codes)
        wref = winners_and_reads(calls, ref, W, P, org.action_codes)
        same_w = sum(int(a["winner"] == b["winner"]) for a, b in zip(w64, w32))
        same_a = sum(int(a["action"] == b["action"]) for a, b in zip(w64, w32) if a["mouth"])
        n_mouth = sum(int(a["mouth"]) for a in w64)
        ref_w = sum(int(a["winner"] == b["winner"]) for a, b in zip(wref, w64))
        report["C_float32_mps"] = {"rows": rowsC, "winners_float64": w64, "winners_float32": w32,
                                   "winners_numba": wref, "same_winner": f"{same_w}/{len(w64)}",
                                   "same_action_mouth_runs": f"{same_a}/{n_mouth}",
                                   "float64_vs_numba_winner": f"{ref_w}/{len(w64)}", "seconds_mps32": s32,
                                   "max_units": max(r["units"] for r in rowsC),
                                   "max_bells": max(r["bells"] for r in rowsC)}
        print(f"C float32 MPS: max units diff {report['C_float32_mps']['max_units']:.3e}, bells "
              f"{report['C_float32_mps']['max_bells']:.3e}; same winner {same_w}/{len(w64)}, same action "
              f"{same_a}/{n_mouth}; float64-vs-numba winners {ref_w}/{len(w64)}; {s32:.1f}s", flush=True)

    # ---- B: a drive-mode organism (the context columns in the step loop) ----------------------------------------
    t0 = time.time()
    orgB, worldB, rngB = grow_and_learn(drive_config(), seed=106, pairs=48)
    ctx_rows = int(np.sum(np.any(orgB.body.context_in != 0, axis=1)))
    injected = False
    if ctx_rows < 4:
        # too few learned context rows to exercise the term: give every hidden unit a random context row at the context
        # length (documented: the purpose is only to compare the two step loops on the same nonzero columns)
        r = np.random.default_rng(9)
        ci = r.standard_normal(orgB.body.context_in.shape) + 1j * r.standard_normal(orgB.body.context_in.shape)
        orgB.body.context_in = ci * (orgB.substrate.context_length / np.linalg.norm(ci, axis=1, keepdims=True))
        injected = True
    callsB, outcomesB, refB = capture_plain(orgB, worldB, rngB, n_learn=1, n_eval=1)
    mineB, secsB = replay_states(callsB, torch.device("cpu"), torch.float64)
    rowsB = compare(callsB, mineB)
    sB = summarize(rowsB)
    sB.update({"learned_context_rows": ctx_rows, "injected_random_rows": injected, "outcomes": outcomesB,
               "torch_cpu_seconds": secsB, "numba_seconds_incl_organism": refB})
    report["B_drive_float64"] = sB
    print(f"B drive mode ({time.time() - t0:.0f}s):", {k: v for k, v in sB.items() if k != "outcomes"}, flush=True)

    # ---- D: the active-set path, every call from its own start ----------------------------------------------------
    org.substrate.sparse, org.substrate.sparse_noise = True, "reduced"     # the active-set path
    with Capture() as capD:
        outcomesD = run_presentations(org, world, rng, n_learn=1, n_eval=1, eval_seed=8)
    mineD, secsD = replay_states(capD.calls, torch.device("cpu"), torch.float64, continuous=False)
    rowsD = compare(capD.calls, mineD)
    sD = summarize(rowsD)
    sD.update({"registers_per_call": sorted({r["registers"] for r in rowsD}), "outcomes": outcomesD,
               "mean_field_calls": sum(int(r["E"]) for r in rowsD)})
    report["D_active_set_float64_per_call"] = sD
    print("D active-set per call:", {k: v for k, v in sD.items() if k != "outcomes"}, flush=True)

    # ---- R: THE RATE STEP (dynamics.py; DESIGN 11.145), the same organism on the plain path, then float32 on MPS -----
    org.substrate.drift_step = "rate"
    callsR, outcomesR, refR = capture_plain(org, world, rng, n_learn=1, n_eval=1)
    org.substrate.drift_step = "euler"
    mineR, secsR = replay_states(callsR, torch.device("cpu"), torch.float64)
    sR = summarize(compare(callsR, mineR))
    sR.update({"rate_calls": f"{sum(int(bool(c['before']['drift_rate'])) for c in callsR)}/{len(callsR)}",
               "outcomes": outcomesR, "torch_cpu_seconds": secsR})
    if torch.backends.mps.is_available():
        mineR32, _ = replay_states(callsR, torch.device("mps"), torch.float32)
        sR["mps32_vs_numba_final_units"] = _maxdiff(mineR32[-1]["units"], callsR[-1]["after"]["state"])
    report["R_rate_step_float64"] = sR
    print("R rate step:", {k: v for k, v in sR.items() if k != "outcomes"}, flush=True)
    report["seconds"] = time.time() - t_all
    if out_path:
        with open(out_path, "w") as f:
            json.dump(report, f, indent=1, default=float)
    return report


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
