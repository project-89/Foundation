"""Evaluate candidate ACTIVE-SET rules on the EXACT path (nothing is changed in the dynamics).

At the start of every dynamics.run call the rule's active set is computed from the substrate's state and the call's
arguments; after the (exact) call we check whether it contained what the exact dynamics produced:
  race winner   (organism._compete calls: argmax of mean |w| over the recorded samples, as organism._winner)
  end-lit       every register lit (power > LIT_THRESHOLD) at the end of the call
  quiet ff      the feedforward inhibition the registers OUTSIDE the set contribute at the end state
Rules: lit(f): power > f * LIT_THRESHOLD at the call's start; match(theta): cue key match >= theta with the predicted
clamped sensory pattern, register not quenched (offset > -4); top(N): the N largest absolute cue drives (not quenched);
answered: registers with nonzero answer couplings.
usage: active_probe.py REPO SEED K PER_COMBO EXTRA.json REGISTERS BANK OUT.json"""
import collections
import json
import sys

import numpy as np

REPO = sys.argv[1]
sys.path[:0] = [REPO + "/experiments"]
from lm_core.organism import dynamics, gate  # noqa: E402
from lm_core.organism.worlds import make_context_world_k  # noqa: E402

seed, K, per_combo = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
extra = json.load(open(sys.argv[5]))
R, BANK, out_path = int(sys.argv[6]), int(sys.argv[7]), sys.argv[8]
CORE = {"selection": "physical", "registers": R, "width": 64, "gap": "decoupled", "gap_every_competition": True,
        "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace",
        "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional",
        "mouth_gap": "gap", "surprise_boost": 5.0, "boost_writes": 3, "heat_rule": "confidence", "nudge": 4.0,
        "boost_rule": "count", "mouth_avoid": 3.0, "avoid_keep": 0.8, "explore_heat": 0.0,
        "bank": BANK, "bank_bells": BANK // R, "bank_source": "slots", "context_weight": 5.0,
        "context_split_bar": -0.3}
world = make_context_world_k(seed, K, 2, width=64)
org = gate.make_organism(dict(CORE, **extra), world, seed)
body, sub = org.body, org.substrate
W, fh = body.width, body.first_hidden
per = (body.n_units - fh) // R
THR = sub.lit_threshold
LIT_F = (1.0, 0.5, 0.25)
THETAS = (0.12, 0.15, 0.18, 0.20)
TOPS = (0, 2, 4, 8)


def caller():
    f = sys._getframe(2)
    while f is not None and f.f_code.co_name in ("run", "wrapped"):
        f = f.f_back
    return f.f_code.co_name if f is not None else "?"


def kind_of(name, target):
    return {"_compete": "race", "_run_gap": "gap", "_tune": "tune"}.get(
        name, "recall" if target is None else "ep") if name != "_clamped_window" or True else None


orig = dynamics.run
calls = []
stats = collections.defaultdict(lambda: collections.defaultdict(list))


def match_and_drive(cue, cue_mask, clamp):
    """normalized cue match and absolute drive per register, with the predicted clamped sensory pattern"""
    s = sub.state[0, :W].copy()
    strength = 6.0 if clamp is None else np.asarray(clamp).ravel()
    pattern = np.where(np.asarray(cue_mask).ravel(), strength * np.exp(1j * np.asarray(cue).ravel()) / 3.0, s)
    #                                                 clamped units settle at amplitude ~2 (= CLAMP / 3)
    keys = body.C[fh:, :W]
    gain = getattr(sub, "input_gain", None)
    g = np.ones(body.n_units - fh) if (gain is None or sub.plasticity > 0) else np.asarray(gain)[fh:]
    cur = np.abs(keys @ pattern)
    match = (cur / (np.linalg.norm(keys, axis=1) * np.linalg.norm(pattern) + 1e-12)).reshape(R, per).mean(axis=1)
    drive = (g * cur).reshape(R, per).mean(axis=1)
    return match, drive


def wrapped(substrate, steps, cue=None, cue_mask=None, target=None, nudge=0.0, excitability_offset=None, rng=None,
            record_every=0, clamp=None):
    name = caller()
    kind = {"_compete": "race", "_run_gap": "gap", "_tune": "tune"}.get(name)
    if kind is None:
        kind = "recall" if target is None else "ep"
    power0 = (np.abs(substrate.state[0, fh:]) ** 2).reshape(R, per).sum(axis=1)
    off = np.zeros(R) if excitability_offset is None else np.asarray(excitability_offset)[fh::per][:R]
    quenched = off <= -4.0
    if cue is not None and substrate.sensory_hidden_scale != 0.0:
        match, drive = match_and_drive(cue, cue_mask, clamp)
    else:
        match, drive = np.zeros(R), np.zeros(R)
    answered = np.any(body.C[W:2 * W, fh:] != 0, axis=0).reshape(R, per).any(axis=1)
    full = orig(substrate, steps, cue, cue_mask, target, nudge, excitability_offset, rng, record_every, clamp)
    power1 = (np.abs(substrate.state[0, fh:]) ** 2).reshape(R, per).sum(axis=1)
    end_lit = set(np.flatnonzero(power1 > THR).tolist())
    winner = None
    if kind == "race" and record_every:
        winner = int(np.argmax(np.abs(full[..., fh:]).reshape(-1, R, per).mean(axis=(0, 2))))
    # the feedforward the registers outside a set would add at the end state
    s = substrate.state[0, :W]
    keys = body.C[fh:, :W]
    gain = getattr(substrate, "input_gain", None)
    ff_match = (np.abs(keys @ s) / (np.linalg.norm(keys, axis=1) * np.linalg.norm(s) + 1e-12)).reshape(R, per).mean(1)
    ff_excess = np.maximum(ff_match - substrate.feedforward_floor, 0.0) if cue is not None else np.zeros(R)
    order = np.argsort(-np.where(quenched, -1.0, drive), kind="stable")
    for f in LIT_F:
        lit0 = power0 > f * THR
        for th in THETAS:
            for top in TOPS:
                for ans in (False, True):
                    A = lit0 | ((match >= th) & ~quenched)
                    if top:
                        A[order[:top]] |= ~quenched[order[:top]]
                    if ans:
                        A |= answered
                    key = (f, th, top, ans)
                    st = stats[kind][key]
                    st.append((int(A.sum()), int(winner is not None and not A[winner]),
                               int(any(not A[m] for m in end_lit)),
                               float(ff_excess[~A].sum()), float(ff_excess.sum())))
    A = (power0 > THR) | ((match >= 0.18) & ~quenched)
    A[order[:8]] |= ~quenched[order[:8]]
    for m in end_lit:
        if not A[m]:
            rank = int(np.flatnonzero(order == m)[0])
            in_use = bool(org.filing.in_use[m])
            print(f"MISS {kind} steps={steps} rec={record_every} reg={m} match={match[m]:.3f} drive_rank={rank} "
                  f"quenched={bool(quenched[m])} off={off[m]:.1f} power0={power0[m]:.3f} power1={power1[m]:.3f} "
                  f"in_use={in_use} answered={bool(answered[m])} lit0={int((power0 > THR).sum())} "
                  f"end_lit={sorted(end_lit)} gain={'none' if gain is None else round(float(np.asarray(gain)[fh + m * per]), 3)}", flush=True)
    calls.append({"kind": kind, "steps": steps, "lit0": int((power0 > THR).sum()), "end_lit": len(end_lit),
                  "answered": int(answered.sum()), "quenched": int(quenched.sum())})
    return full


dynamics.run = wrapped
rng = np.random.default_rng([seed, 326])
combos = [(c, t) for c in range(K) for t in (K, K + 1)]
order = [combo for combo in combos for _ in range(per_combo)]
rng.shuffle(order)
for c, t in order:
    noisy, mask = world.present(c, rng, 1)
    org.learn_from_reward(noisy[0], mask[0], lambda a, c=c: world.reward(c, a))
    noisy, mask = world.present(t, rng, 1)
    org.learn_from_reward(noisy[0], mask[0], lambda a, c=c, t=t: world.reward_after(c, t, a))
steps_by_kind = collections.Counter()
for cinfo in calls:
    steps_by_kind[cinfo["kind"]] += cinfo["steps"]
total_steps = sum(steps_by_kind.values())
print(f"seed {seed} K={K} R={R} bank={BANK}: {len(order)} pairs, {len(calls)} calls, steps {dict(steps_by_kind)}; "
      f"answered at end {calls[-1]['answered']}, in use {int(org.filing.in_use.sum())}")
summary = {}
for key in [(f, th, top, ans) for f in LIT_F for th in THETAS for top in TOPS for ans in (False, True)]:
    row = {}
    wsize = 0.0
    for kind, d in stats.items():
        a = np.array(d[key])
        row[kind] = {"mean_size": float(a[:, 0].mean()), "max_size": int(a[:, 0].max()),
                     "winner_missed": int(a[:, 1].sum()), "end_lit_missed": int(a[:, 2].sum()), "n": len(a),
                     "quiet_ff_share": float(a[:, 3].sum() / max(a[:, 4].sum(), 1e-12))}
        wsize += row[kind]["mean_size"] * steps_by_kind[kind] / total_steps
    row["step_weighted_size"] = wsize
    summary[str(key)] = row
json.dump({"summary": summary, "steps_by_kind": steps_by_kind, "calls": calls}, open(out_path, "w"))
print("rule (lit_f, theta, top, answered): step-weighted mean |A| | race winner missed / races | end-lit missed (all kinds)"
      " | quiet ff share (race)")
for key, row in summary.items():
    misses = sum(row[k]["end_lit_missed"] for k in row if k != "step_weighted_size")
    n = sum(row[k]["n"] for k in row if k != "step_weighted_size")
    r = row.get("race", {})
    print(f"{key:24s} |A| {row['step_weighted_size']:6.1f} (race max {r.get('max_size', 0):3d}) | winner missed "
          f"{r.get('winner_missed', 0):3d}/{r.get('n', 0)//2} | race end-lit missed {r.get('end_lit_missed', 0):3d}/{r.get('n', 0)} | all end-lit missed {misses:3d}/{n} | quiet ff "
          f"{r.get('quiet_ff_share', 0):.4f}")
