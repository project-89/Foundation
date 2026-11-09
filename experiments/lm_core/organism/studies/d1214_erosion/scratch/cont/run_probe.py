"""CONTINUATION from the spill diagnostic's pickle (post hoc, no line; DESIGN 11.214's ladder, L16 106 tag 0).
Loads the organism pickled at P0 (diag/org_P{P0}.pkl: a deep copy taken right after trial 16 P0, hooks off), rebuilds
the world, the training order and the training stream's state at that trial (world.present draws only presentation
noise, so replaying the first 16 P0 trials' presentations restores it), and runs history_world's training loop from
there to the end, then the run's own evaluation (run_probe.evaluate_copy). Named run_probe.py so the ladder driver
counts it; the snapshot's run_probe is imported.

VARIANT (argv[2]):
  asbuilt  nothing changed. Read-only recorders: at every failure reaching more than one slot, each slot's own cut
           (the _phys_cut its own evidence step decides) beside the one cut weaken_answer applies to every lit slot (the
           last slot's), with each slot's confidence before; every answer write (trial, position, rewarded write or
           failure cut, routed slot, action, the lit set, the cut applied and each lit slot's own); at every target
           trial, before it, every slot's answer along each action (|code^H A|) and confidence, and after it the
           winner, its action, the outcome and whether the avoidance coupling was on in its recall (OUT.rec.npz). VALIDITY with PATH 0: the curve from trial 16 P0 and the
           evaluation (target, nulls, contexts, fillers) equal the original run's exactly.
  percut   each lit slot's answer cut is its own evidence step's (as organism.py documents it: protect "chance" = no
           cut while the slot's confidence is at least 0.4; a sibling failure leaves the slot's answer; a slot that
           took no evidence step is not cut). Everything else as built.
  noavoid  mouth_avoid 0 from P0 on (the avoidance coupling off).
  anscap   every slot's answer couplings (C[mouth, slot] and its transpose) scaled down to Frobenius norm ANSCAP (env,
           default 3.0) whenever they exceed it: once at the pickle, then after every answer write on the slots it
           reached (a local homeostatic rule: each slot scales its own coupling to the mouth). Tests whether the
           over-trained filler slots' answer strength (median 6.8 at P 160 against 1.0 for target slots) causes the
           late loss.
PATH (argv[3]): 0 = the original training stream; k > 0 = the stream re-seeded at P0 with [seed, 326, 7001, k] (the same
order of trials, other presentation noise), for matched noise paths across variants.
usage: run_probe.py PKL VARIANT PATH OUT.json   (env CONT_SMOKE=1: the diagnostic's smoke setting, seed 105, D4, 16)"""
import json
import os
import pickle
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SNAP = "/Users/parzival/workspace/foundation-runs/run-5b55b83a2/experiments/lm_core/organism/studies"
sys.path = [os.path.join(SNAP, "d1213_law")] + [p for p in sys.path[1:] if os.path.abspath(p or ".") != HERE]
import run_probe as rp  # noqa: E402  (the snapshot's; its imports install the vocabulary world)

assert os.path.dirname(os.path.abspath(rp.__file__)) == os.path.join(SNAP, "d1213_law"), rp.__file__
hw = rp.hw
PKL, VARIANT, PATH, OUT = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
assert VARIANT in ("asbuilt", "percut", "noavoid", "anscap"), VARIANT
ANSCAP = float(os.environ.get("ANSCAP", "3.0"))     # anscap: the cap on each slot's answer-coupling norm
SMOKE = os.environ.get("CONT_SMOKE") == "1"
SEED, K, DEPTH, PER = (105, 8, 4, 16) if SMOKE else (106, 8, 16, 256)
REF = (os.path.join(HERE, "..", "diag", "smoke", "smoke.json") if SMOKE
       else "/Users/parzival/workspace/foundation-runs/d1213/runs/L16_106_t0.json")
T = 2
t0 = time.time()
world, fillers = hw.make_history_world(SEED, K, DEPTH, T, width=64)
contexts, targets = list(range(K)), list(range(K, K + T))
combos = [(c, t) for c in contexts for t in targets]
rng = np.random.default_rng([SEED, 326])
order = [combo for combo in combos for _ in range(PER)]
rng.shuffle(order)
org = pickle.load(open(PKL, "rb"))
P0 = int(os.path.basename(PKL).split("_P")[1].split(".")[0])
i0 = len(combos) * P0
for c, t in order[:i0]:                                   # the training stream's draws up to the pickle
    world.present(c, rng, 1)
    for f in fillers:
        world.present(f, rng, 1)
    world.present(t, rng, 1)
if PATH > 0:
    rng = np.random.default_rng([SEED, 326, 7001, PATH])

# ---- recorders (read-only) and the variants -------------------------------------------------------------------
rec = {"multi_fail": 0, "slots_seen": 0, "over": 0, "under": 0, "equal": 0, "over_protected": 0, "over_full": 0,
       "under_routed": 0, "weaken_calls": 0, "weaken_multi": 0, "not_in_steps": 0}
cur = {"own": {}, "conf": {}, "slots": None}
f_phys, f_step, f_weaken = org._physical_evidence, org._slow_units_step, org.weaken_answer
f_toward, f_respond, f_avoid = org.learn_toward, org.respond, org._mouth_avoidance
now = {"i": -1, "pos": None, "reg": -1, "act": -1, "avoid": None, "recall": (-1, -1, -1.0, -1, -1.0)}
writes = []          # (trial, pos 0/1/2, kind 0 = rewarded write / 1 = failure cut, routed, action, shared cut, lit...)
lit_flat, lit_n, own_flat = [], [], []
trials, blocks, confs, recalls = [], [], [], []


def lit_now():
    first, per = org.body.first_hidden, len(org.body.register_units(0))
    power = (np.abs(org.substrate.state[0, first:]) ** 2).reshape(-1, per).sum(axis=1)
    return [int(m) for m in np.flatnonzero(power > org.substrate.lit_threshold)]


def answer_block():
    body, C = org.body, org.body.C
    mouth = np.asarray(org._mouth_units)
    codes_ = np.exp(1j * np.asarray(org.action_codes, float))
    codes_ = codes_ / np.linalg.norm(codes_, axis=1, keepdims=True)
    out_ = np.zeros((body.registers, codes_.shape[0] + 1), np.float32)
    for m in range(body.registers):
        A = C[np.ix_(mouth, body.register_units(m))]
        out_[m, :-1] = np.linalg.norm(codes_.conj() @ A, axis=1)
        out_[m, -1] = np.linalg.norm(A)
    return out_


def respond(cue, mask, learn=True, rng=None):
    r = f_respond(cue, mask, learn, rng)
    if learn:
        now["reg"], now["act"] = int(r.register), int(r.action)
    return r


def mouth_avoidance(register):
    M = f_avoid(register)
    now["avoid"] = M is not None
    if now["pos"] == 2:          # the target's recall is about to run: who is lit, and with what share of the power
        first, per = org.body.first_hidden, len(org.body.register_units(0))
        power = (np.abs(org.substrate.state[0, first:]) ** 2).reshape(-1, per).sum(axis=1)
        lit = np.flatnonzero(power > org.substrate.lit_threshold)
        tot = float(power[lit].sum()) if len(lit) else 0.0
        others = [m for m in lit if m != int(register)]
        sec = max(others, key=lambda m: power[m]) if others else -1
        now["recall"] = (len(lit), int(register), float(power[int(register)]) / tot if tot > 0 else -1.0, int(sec),
                         float(power[sec]) / tot if (tot > 0 and sec >= 0) else -1.0)
    return M


def cap_answers(regs):
    """anscap: scale each listed slot's answer couplings down to norm ANSCAP (both directions, C stays Hermitian)."""
    C, mouth = org.body.C, np.asarray(org._mouth_units)
    for m in regs:
        units = org.body.register_units(int(m))
        A = C[np.ix_(mouth, units)]
        nrm = float(np.linalg.norm(A))
        if nrm > ANSCAP:
            A = A * (ANSCAP / nrm)
            C[np.ix_(mouth, units)] = A
            C[np.ix_(units, mouth)] = A.conj().T
            rec["capped"] = rec.get("capped", 0) + 1


def learn_toward(cue, mask, target_code, after_success):
    lit = lit_now() if org.last_search_accepted else []
    out_ = f_toward(cue, mask, target_code, after_success)
    if VARIANT == "anscap" and lit:
        cap_answers(lit)
    if org.last_search_accepted:
        writes.append((now["i"], now["pos"], 0, int(org.current_register), int(org._produced_action), 0.0))
        lit_flat.extend(lit); lit_n.append(len(lit)); own_flat.extend([0.0] * len(lit))
    return out_


def physical_evidence(register, rewarded, cue=None, mask=None):
    cur["own"], cur["conf"] = {}, {}
    cur["slots"] = list(org._outcome_slots) if org._outcome_slots is not None else [int(register)]
    cur["routed"] = int(register)
    return f_phys(register, rewarded, cue, mask)


def slow_units_step(m, rewarded, cue, mask):
    conf = org.filing.confidence
    cur["conf"][int(m)] = float(conf[int(m)]) if conf is not None else 0.0
    out = f_step(m, rewarded, cue, mask)
    if not rewarded and org._phys_cut is not None:
        cur["own"][int(m)] = float(org._phys_cut)        # a failing slot's step always sets it (protect "chance")
    return out


def weaken_answer():
    if not org.last_search_accepted:
        return f_weaken()
    rec["weaken_calls"] += 1
    shared = org._phys_cut
    lit = lit_now()
    writes.append((now["i"], now["pos"], 1, int(org.current_register), int(org._produced_action),
                   float(shared) if shared is not None else -1.0))
    lit_flat.extend(lit); lit_n.append(len(lit)); own_flat.extend([cur["own"].get(m, -1.0) for m in lit])
    if len(lit) > 1:
        rec["weaken_multi"] += 1
        rec["multi_fail"] += 1
        for m in lit:
            rec["slots_seen"] += 1
            own = cur["own"].get(m)
            if own is None:
                rec["not_in_steps"] += 1
                own = 0.0
            s = float(shared) if shared is not None else 0.0
            if s > own + 1e-12:
                rec["over"] += 1
                rec["over_protected"] += int(cur["conf"].get(m, 0.0) >= 0.4)
                rec["over_full"] += int(s >= 1.0)
            elif s < own - 1e-12:
                rec["under"] += 1
                rec["under_routed"] += int(m == cur.get("routed"))
            else:
                rec["equal"] += 1
    if VARIANT != "percut":
        out_ = f_weaken()
        if VARIANT == "anscap" and lit:
            cap_answers(lit)
        return out_
    # percut: weaken_answer's directional branch (failure_write "directional"), each slot with its own cut
    code = np.exp(1j * np.asarray(org.action_codes[org._produced_action], dtype=float))
    code = code / np.linalg.norm(code)
    targets = org._lit_registers() if org.write_target == "lit" else [org.current_register]
    for m in targets:
        cut = cur["own"].get(int(m), 0.0)
        if cut <= 0.0:
            continue
        C, units, mouth = org.body.C, org.body.register_units(m), org._mouth_units
        A = C[np.ix_(mouth, units)]
        A = A - cut * np.outer(code, code.conj() @ A)
        C[np.ix_(mouth, units)] = A
        C[np.ix_(units, mouth)] = A.conj().T


assert org.failure_write == "directional" and org.evidence == "physical" and org.write_target == "lit"
assert getattr(org, "failure_credit", None) is None and getattr(org, "failure_rule", "halve") != "clear_when_open"
org._physical_evidence, org._slow_units_step, org.weaken_answer = physical_evidence, slow_units_step, weaken_answer
org.learn_toward, org.respond, org._mouth_avoidance = learn_toward, respond, mouth_avoidance
if VARIANT == "noavoid":
    org.mouth_avoid = 0.0
if VARIANT == "anscap":
    cap_answers(range(org.body.registers))
    print(f"anscap {ANSCAP}: capped {rec.get('capped', 0)} slots at the pickle", flush=True)

# ---- history_world's training loop, from trial i0 ---------------------------------------------------------------
stats0 = dict(org.filing.stats)
curve = []
STOP = int(os.environ.get("CONT_STOP", "0"))       # > 0: stop after this many trials and compare the prefix
for i in range(i0, len(order)):
    if STOP and i >= STOP:
        break
    c, t = order[i]
    now["i"] = i
    org.oracle_class = None
    now["pos"] = 0
    noisy, mask = world.present(c, rng, 1)
    org.learn_from_reward(noisy[0], mask[0], lambda a, c=c: world.reward(c, a))
    now["pos"] = 1
    for f in fillers:
        noisy, mask = world.present(f, rng, 1)
        org.learn_from_reward(noisy[0], mask[0], lambda a, f=f: world.reward(f, a))
    org.oracle_class = c % 4
    now["pos"], now["avoid"], now["reg"], now["act"] = 2, None, -1, -1
    now["recall"] = (-1, -1, -1.0, -1, -1.0)
    blocks.append(answer_block())
    confs.append(np.asarray(org.filing.confidence, np.float32).copy() if org.filing.confidence is not None
                 else np.zeros(org.body.registers, np.float32))
    noisy, mask = world.present(t, rng, 1)
    ok = int(org.learn_from_reward(noisy[0], mask[0], lambda a, c=c, t=t: world.reward_after(c, t, a))[1])
    curve.append(ok)
    trials.append((i, c, t, now["reg"], now["act"], ok, -1 if now["avoid"] is None else int(now["avoid"])))
    recalls.append(now["recall"])
if STOP:                                               # the prefix check: the curve against the reference run's
    ref_curve = json.load(open(REF))["train_curve"][i0:STOP]
    same = [int(x) for x in curve] == [int(x) for x in ref_curve]
    print(f"PREFIX {i0}-{STOP} ({VARIANT}, path {PATH}): {'IDENTICAL' if same else 'DIFFERS'} to the reference "
          f"(this {np.mean(curve):.4f}, reference {np.mean(ref_curve):.4f})", flush=True)
    sys.exit(0)
print(f"trained from P {P0} ({VARIANT}, path {PATH}): last-{len(curve)} target {np.mean(curve):.4f} "
      f"({time.time() - t0:.0f}s)", flush=True)
for k in ("_physical_evidence", "_slow_units_step", "weaken_answer", "learn_toward", "respond", "_mouth_avoidance"):
    org.__dict__.pop(k, None)
try:                                                   # the trained organism, before its evaluation moves it
    with open(OUT + ".final.pkl", "wb") as fh:
        pickle.dump(org, fh, protocol=pickle.HIGHEST_PROTOCOL)
except Exception as e:                                 # noqa: BLE001  (reported; the run goes on)
    print(f"final pickle failed: {e!r}", flush=True)
np.savez_compressed(OUT + ".rec.npz", trials=np.array(trials, np.int64), blocks=np.array(blocks, np.float32),
                    confs=np.array(confs, np.float32), writes=np.array([w_[:5] for w_ in writes], np.int64),
                    w_cut=np.array([w_[5] for w_ in writes], np.float64), lit_n=np.array(lit_n, np.int64),
                    lit=np.array(lit_flat, np.int64), own_cut=np.array(own_flat, np.float64),
                    recall_n=np.array([r_[0] for r_ in recalls], np.int64),
                    recall_reg=np.array([r_[1] for r_ in recalls], np.int64),
                    recall_share=np.array([r_[2] for r_ in recalls], np.float64),
                    recall_second=np.array([r_[3] for r_ in recalls], np.int64),
                    recall_second_share=np.array([r_[4] for r_ in recalls], np.float64))
codes = np.asarray(world.cue_codes)
tr = {"match": [], "reading": [], "rows": []}
normal, shuffled, frozen, registers = rp.evaluate_copy(org, world, fillers, SEED, combos, contexts, targets, codes, tr)
stats = {k: v - stats0.get(k, 0) for k, v in org.filing.stats.items() if isinstance(v, (int, float))}
out = {"variant": VARIANT, "path": PATH, "P0": P0, "seed": SEED, "depth": DEPTH, "per_combo": PER, "curve": curve,
       "eval": normal, "shuffled": shuffled, "frozen": frozen, "in_use": int(org.filing.in_use.sum()),
       "cuts": rec, "stats_delta": stats, "seconds": time.time() - t0}
ref = json.load(open(REF))
valid = None
if VARIANT == "asbuilt" and PATH == 0:
    same_curve = list(ref["train_curve"][i0:]) == curve
    same_eval = all(abs(ref[k]["target"] - out[k]["target"]) < 1e-12 for k in ("eval", "shuffled", "frozen"))
    same_eval = same_eval and abs(ref["eval"]["context"] - normal["context"]) < 1e-12
    valid = bool(same_curve and same_eval)
    out["valid"] = {"same_curve": bool(same_curve), "same_eval": bool(same_eval)}
json.dump(out, open(OUT, "w"))
print(f"eval {normal['target']:.4f} shuffled {shuffled['target']:.4f} frozen {frozen['target']:.4f} "
      f"(original {ref['eval']['target']:.4f}); cuts {rec}", flush=True)
if valid is not None:
    print("CONTINUATION REPRODUCES THE ORIGINAL" if valid else f"CONTINUATION DIFFERS: {out['valid']}", flush=True)
    sys.exit(0 if valid else 5)
