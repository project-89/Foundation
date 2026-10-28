"""TASK 3: when does each window's outcome become fixed? (instrumentation only; the dynamics are unchanged)

dynamics.run is wrapped: every call is run with record_every=1 (recording is a copy of the state, it does not touch the
trajectory or the noise draws), and the organism receives exactly the records it asked for (every record_every-th
state, as the original run returns them). The 600-step unrecorded part and the 200-step recorded part of each window
are joined (800 states) and analysed with what the organism actually reads from that window:

  race   (organism._compete; also novelty / split races): winner = argmax over registers of the mean |w| over the
         register's units and the 50 recorded samples (organism._winner). Measured:
           lead_fixed  first step from which the instantaneous leader (argmax of mean |w| at that step) is the
                       eventual winner at every later step
           read_fixed  first step s (>= 199) from which a read of the 50 samples (every 4th step) ending at s gives the
                       eventual winner at every later s (what _winner would return if the window ended at s)
  recall (organism._clamped_window, no target): the answer = read_mouth(final state). Measured:
           answer_fixed  first step from which read_mouth(state) equals the final answer at every later step
  ep_toward / ep_away (organism._ep_measure, nudge +/-): the write uses pair correlations over the 50 recorded samples.
         No discrete outcome; measured: answer_fixed (as recall, nudged mouth) and target_settle: first step from which
         the mouth's overlap with the target code, |mean exp(i(phase - target))|, stays within 0.05 of its mean over the
         recorded part (the 200 steps the rule averages).

usage: window_timing.py REPO SEED K PER_COMBO EXTRA.json OUT.json
"""
import json
import sys
import time

import numpy as np

REPO = sys.argv[1]
sys.path[:0] = [REPO + "/experiments"]
from lm_core.organism import dynamics, gate  # noqa: E402
from lm_core.organism.body import read_mouth  # noqa: E402
from lm_core.organism.worlds import make_context_world_k  # noqa: E402

seed, K, per_combo, out_path = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[6]
extra = json.load(open(sys.argv[5]))
CORE = {"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": True,
        "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace",
        "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional",
        "mouth_gap": "gap", "surprise_boost": 5.0, "boost_writes": 3, "heat_rule": "confidence", "nudge": 4.0,
        "boost_rule": "count", "mouth_avoid": 3.0, "avoid_keep": 0.8, "explore_heat": 0.0,
        "bank": 384, "bank_source": "slots", "context_weight": 5.0, "context_split_bar": -0.3}

world = make_context_world_k(seed, K, 2, width=64)
org = gate.make_organism(dict(CORE, **extra), world, seed)
body = org.body
R, fh, W = body.registers, body.first_hidden, body.width
per = (body.n_units - fh) // R
codes = np.asarray(org.action_codes)

orig_run = dynamics.run
pending = {}
windows = []
other_steps = {}


def last_change(seq, final):
    """first index from which seq equals `final` at every later index (len(seq) if the last element differs)"""
    bad = np.flatnonzero(np.asarray(seq) != final)
    return 0 if bad.size == 0 else int(bad[-1]) + 1


def caller_name():
    f = sys._getframe(2)
    while f is not None and f.f_code.co_name in ("run", "wrapped"):
        f = f.f_back
    return f.f_code.co_name if f is not None else "?"


def analyse(kind, traj, record_every, target):
    """traj: (800, n_units) complex, the whole window"""
    T = traj.shape[0]
    rec = traj[record_every - 1::record_every]                      # what the organism received (last part only)
    rec = rec[-(200 // record_every):]
    out = {"kind": kind, "steps": T}
    if kind == "race":
        amp = np.abs(traj[:, fh:]).reshape(T, R, per).mean(axis=2)  # (T, R): each register's mean |w| per step
        winner = int(np.argmax(np.abs(rec[:, fh:]).reshape(-1, R, per).mean(axis=(0, 2))))
        leader = np.argmax(amp, axis=1)
        out["winner"] = winner
        out["lead_fixed"] = last_change(leader, winner)
        # trailing 50-sample reads (every 4th step) ending at s, for s = 199 .. T-1
        sampled = amp[3::4]                                         # samples at steps 3, 7, ..., T-1
        csum = np.concatenate([np.zeros((1, R)), np.cumsum(sampled, axis=0)])
        n = 50
        reads = [(int(np.argmax(csum[i + 1] - csum[i + 1 - n])), 4 * i + 3) for i in range(n - 1, len(sampled))]
        rw = [r for r, _ in reads]
        k = last_change(rw, winner)
        out["read_fixed"] = reads[k][1] if k < len(reads) else T
        amp_end = amp[-1]
        srt = np.sort(amp_end)
        out["final_margin"] = float(srt[-1] - srt[-2])
        # margin rule: first step from which the eventual winner leads the runner-up by >= 0.3 in mean |w| for good
        other = np.max(np.delete(amp, winner, axis=1), axis=1)
        out["margin03_fixed"] = last_change(amp[:, winner] - other >= 0.3, True)
    else:
        mouth = traj[:, W:2 * W]
        answers = read_mouth(mouth, codes)                          # (T,)
        final = int(answers[-1])
        out["answer"] = final
        out["answer_fixed"] = last_change(answers, final)
        phases = np.angle(mouth)
        scores = np.abs(np.mean(np.exp(1j * (phases[:, None, :] - codes[None, :, :])), axis=2))   # (T, actions)
        top = np.sort(scores[-1])
        out["final_score"], out["final_margin"] = float(top[-1]), float(top[-1] - top[-2])
        # the answer read from the mouth's phasors averaged over the trailing 50 steps (a smoothed read, NOT what the
        # organism does): when does it become and stay the final instantaneous answer?
        ph = np.exp(1j * phases)
        cs = np.concatenate([np.zeros((1, W), complex), np.cumsum(ph, axis=0)])
        smooth = np.array([np.argmax(np.abs(np.mean(np.exp(1j * (np.angle(cs[s + 1] - cs[max(s - 49, 0)])[None, :]
                                                                   - codes)), axis=1))) for s in range(T)])
        out["smooth_answer_final"] = int(smooth[-1])
        out["smooth_fixed"] = last_change(smooth, int(smooth[-1]))
        if target is not None:
            phase = np.angle(mouth)
            ov = np.abs(np.mean(np.exp(1j * (phase - np.asarray(target).ravel()[None, :])), axis=1))
            level = ov[-200:].mean()
            out["target_level"] = float(level)
            out["target_settle"] = last_change(np.abs(ov - level) <= 0.05, True)
            run50 = np.convolve(ov, np.ones(50) / 50, mode="full")[:T]          # trailing 50-step mean (short at start)
            run50[:49] = np.cumsum(ov[:49]) / np.arange(1, 50)
            out["target_settle50"] = last_change(np.abs(run50 - level) <= 0.05, True)
            out["target_start"] = float(ov[:10].mean())
    return out


def wrapped(substrate, steps, cue=None, cue_mask=None, target=None, nudge=0.0, excitability_offset=None, rng=None,
            record_every=0, clamp=None):
    name = caller_name()
    full = orig_run(substrate, steps, cue, cue_mask, target, nudge, excitability_offset, rng, record_every=1,
                    clamp=clamp)
    if record_every:
        records = full[record_every - 1::record_every]
    else:
        records = np.empty((0,) + full.shape[1:], dtype=np.complex128)
    kind = None
    if name == "_compete":
        kind = "race"
    elif name == "_clamped_window":
        kind = "recall" if target is None else ("ep_toward" if nudge > 0 else "ep_away")
    if kind is None:
        other_steps[name] = other_steps.get(name, 0) + steps
    elif record_every == 0:
        pending[kind] = full[:, 0, :]
    else:
        first = pending.pop(kind, np.empty((0, full.shape[2]), dtype=np.complex128))
        traj = np.concatenate([first, full[:, 0, :]])
        windows.append(analyse(kind, traj, record_every, target))
    return records


dynamics.run = wrapped
rng = np.random.default_rng([seed, 326])
combos = [(c, t) for c in range(K) for t in (K, K + 1)]
order = [combo for combo in combos for _ in range(per_combo)]
rng.shuffle(order)
t0 = time.time()
curve = []
for c, t in order:
    noisy, mask = world.present(c, rng, 1)
    org.learn_from_reward(noisy[0], mask[0], lambda a, c=c: world.reward(c, a))
    noisy, mask = world.present(t, rng, 1)
    curve.append(int(org.learn_from_reward(noisy[0], mask[0], lambda a, c=c, t=t: world.reward_after(c, t, a))[1]))
import hashlib
print("C+state sha1", hashlib.sha1(org.body.C.tobytes() + org.substrate.state.tobytes()).hexdigest()[:12])
print(f"{len(order)} pairs in {time.time() - t0:.0f}s; target wins {sum(curve)}; windows {len(windows)}; "
      f"other steps {other_steps}", flush=True)


def summ(vals, T=800):
    v = np.asarray(vals, float)
    need = v + 1                                                    # steps up to and including the fixing step
    return {"n": int(v.size), "median": float(np.median(v)), "p90": float(np.percentile(v, 90)),
            "max": float(v.max()), "mean": float(v.mean()),
            "fraction_of_steps_after_fixed": float(np.sum(T - np.minimum(need, T)) / (T * v.size)),
            "share_fixed_by_200": float(np.mean(v < 200)), "share_fixed_by_400": float(np.mean(v < 400)),
            "share_fixed_by_600": float(np.mean(v < 600)), "share_never_before_end": float(np.mean(v >= T - 1))}


for i, w in enumerate(windows):
    w["index"] = i
half = len(windows) // 2
summary = {}
for kind, keys in (("race", ("lead_fixed", "read_fixed", "margin03_fixed")), ("recall", ("answer_fixed", "smooth_fixed")),
                   ("ep_toward", ("answer_fixed", "target_settle", "target_settle50")),
                   ("ep_away", ("answer_fixed", "target_settle", "target_settle50"))):
    ws = [w for w in windows if w["kind"] == kind]
    if not ws:
        continue
    summary[kind] = {k: summ([w[k] for w in ws]) for k in keys}
    summary[kind + " (first half of training)"] = {k: summ([w[k] for w in ws if w["index"] < half]) for k in keys}
    summary[kind + " (second half of training)"] = {k: summ([w[k] for w in ws if w["index"] >= half]) for k in keys}
    if kind != "race":
        for lo, hi in ((0.0, 0.1), (0.1, 0.3), (0.3, 1.01)):
            sel = [w for w in ws if lo <= w["final_margin"] < hi]
            if sel:
                summary[f"{kind} (final score margin {lo}-{hi})"] = {k: summ([w[k] for w in sel]) for k in keys}
for kind in summary:
    for k, v in summary[kind].items():
        print(f"{kind:45s} {k:16s} n={v['n']:4d} median={v['median']:6.0f} p90={v['p90']:6.0f} max={v['max']:4.0f} "
              f"after_fixed={v['fraction_of_steps_after_fixed']:.3f} by200={v['share_fixed_by_200']:.2f} "
              f"by400={v['share_fixed_by_400']:.2f} by600={v['share_fixed_by_600']:.2f} at_end={v['share_never_before_end']:.2f}")
json.dump({"summary": summary, "windows": windows, "other_steps": other_steps, "curve": curve}, open(out_path, "w"))
