"""TRACE AT DEPTH, second form (development probe; no claim; DESIGN 11.150): probe_trace.py plus, at every target onset
of every 4th training trial and of the normal evaluation, the whole row-match vector (which slots' rows answer the
reading) with the trial's homes (context, fillers, target), and at the evaluation targets the bells' complex states
and slow averages (the phase test; whether the slow average cancels the context). The reading recorded is the
organism's own (_read_bells: with read_floor or read_pool as configured). The rest as in probe_trace.py: why nothing learns at DEPTH 16, with the write gate or
without. d378's long world, run exactly as history_world.main, with read-only hooks on the organism's respond and
learn_from_reward (the run's own JSON is written as usual and its numbers are unchanged; the trace goes to
OUT.trace.npz):
  every presentation (training and the normal evaluation): its place in the trial (0 the context, 1..DEPTH-1 the
     fillers, DEPTH the target), the cue (nearest clean code), its home, and the channel its home had into the bank
     (the write gate's 1 - T[prev, home]; 1 without a gate);
  every target onset: the bells' amplitudes at the trial's context home by rate against the other slots' (mean and
     max) and the fillers' homes', the onset reading (the rows' input, as _gain_onset computes it; kept for the
     normal evaluation), the target home's row match against the best other row, and (training) the reward.
Question: at the target, is the context still in the bells (the information), and do the rows learn to read it?
usage (from the snapshot's studies/d378_long): python3 probe_trace.py SEED DEPTH OUT PER_COMBO EXTRA_JSON"""
import json
import sys

import numpy as np

sys.path[:0] = ["."]
import history_world_long  # noqa: E402,F401  (installs the long world in history_world)
import history_world as hw  # noqa: E402
from lm_core.organism import gate  # noqa: E402

seed, depth, out, per_combo = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4])
extra = json.loads(sys.argv[5])
K, T = 8, 2
n_train = K * T * per_combo                      # training trials; then the normal evaluation, then the two nulls
n_eval = K * T * hw.EVAL_PER_COMBO
L = depth + 1                                    # presentations per trial
_make = gate.make_organism
rec = {"pres": [], "tgt": [], "reading": [], "reading_ctx": [], "match_all": [], "match_trial": [], "roles": [],
       "z_eval": [], "m_eval": [], "bias_w": [], "match_ctx": []}


def make(config, world, s, tag):
    org = _make(config, world, s, tag)
    codes = np.asarray(world.cue_codes)
    R = org.body.registers
    state = {"n": 0, "ctx_home": -1, "ctx": -1, "fill_homes": set(), "last_tgt": None}
    _respond, _learn = org.respond, org.learn_from_reward

    def cue_of(cue, mask):
        c, m = np.ravel(cue), np.ravel(mask).astype(bool)
        return int(np.argmax(np.abs((np.exp(1j * (c[None, :] - codes)) * m[None, :]).sum(1))))

    def respond(cue, mask, *a, **kw):
        n = state["n"]
        state["n"] += 1
        trial, pos = divmod(n, L)
        if trial >= n_train + n_eval:                 # the two nulls' passes: not traced
            return _respond(cue, mask, *a, **kw)
        q = cue_of(cue, mask)
        sub = org.substrate
        onset = None
        if pos == depth:
            amp = np.abs(sub.bank_state[0])
            nr = amp.size // R
            A = amp[: nr * R].reshape(nr, R)
            ch = state["ctx_home"]
            others = [m for m in range(R) if m != ch and m not in state["fill_homes"]]
            fh = sorted(state["fill_homes"] - {ch})
            if hasattr(org, "_read_bells"):              # the organism's own reading (11.152: read_floor, read_pool)
                reading = org._read_bells(amp)
            else:
                reading = sub.context_read * (amp - sub.amp_mean)
            z_now, m_now = sub.bank_state[0].astype(np.complex64), np.asarray(sub.amp_mean, np.float32).copy()
            nrm = float(np.linalg.norm(reading))
            onset = {"amp_ctx": A[:, ch].tolist() if ch >= 0 else [np.nan] * nr,
                     "amp_other_mean": A[:, others].mean(1).tolist(), "amp_other_max": A[:, others].max(1).tolist(),
                     "amp_fill_mean": A[:, fh].mean(1).tolist() if fh else [np.nan] * nr,
                     "reading": (reading / nrm if nrm > 0 else reading).astype(np.float32)}
        r = _respond(cue, mask, *a, **kw)
        home = int(r.register)
        res = getattr(sub, "bank_resource", None)
        g = float(res[home]) if res is not None else 1.0
        rec["pres"].append((trial, pos, q, home, g, int(trial < n_train)))
        if pos == 0:
            state["ctx_home"], state["ctx"], state["fill_homes"] = home, q, set()
        elif pos < depth:
            state["fill_homes"].add(home)
        else:
            match = np.asarray(getattr(org, "_gain_match", np.zeros(R)), float)
            mo = np.delete(match, home) if match.size == R else match
            row = {"trial": trial, "ctx": state["ctx"], "ctx_home": state["ctx_home"], "tgt": q, "home": home,
                   "match_home": float(match[home]) if match.size == R else np.nan,
                   "match_other_max": float(mo.max()) if mo.size else np.nan, "rewarded": -1,
                   **{k: v for k, v in onset.items() if k != "reading"}}
            rec["tgt"].append(row)
            state["last_tgt"] = row
            if trial >= n_train:                      # the normal evaluation: keep the reading
                rec["reading"].append(onset["reading"])
                rec["reading_ctx"].append(state["ctx"])
                rec["z_eval"].append(z_now)
                rec["m_eval"].append(m_now)
            if (trial >= n_train or trial % 4 == 0) and match.size == R:
                rec["match_all"].append(match.astype(np.float32))
                rec["match_trial"].append(trial)
                bw = getattr(org.body, "bias_w", None)      # bias_line (11.203): each row's line weight at the onset
                mc = getattr(org, "_gain_match_ctx", None)   # ... and the context part of its match (11.207)
                if bw is not None and mc is not None:
                    rec["bias_w"].append(np.asarray(bw, np.float32).copy())
                    rec["match_ctx"].append(np.asarray(mc, np.float32).copy())
                role = np.zeros(R, np.int8)           # 0 other, 1 a filler home, 2 the context home, 3 the target home
                for fh in state["fill_homes"]:
                    role[fh] = 1
                if state["ctx_home"] >= 0:
                    role[state["ctx_home"]] = 2
                role[home] = 3
                rec["roles"].append(role)
        return r

    def learn_from_reward(cue, mask, is_rewarded):
        before = state["n"]
        out_ = _learn(cue, mask, is_rewarded)
        if state["n"] > before and (state["n"] - 1) % L == depth and state["last_tgt"] is not None:
            state["last_tgt"]["rewarded"] = int(out_[1])
        return out_

    org.respond, org.learn_from_reward = respond, learn_from_reward
    return org


gate.make_organism = make
hw.main(seed, K, depth, out, per_combo, extra)
tg = rec["tgt"]
line = {} if not rec["bias_w"] else {"bias_w": np.array(rec["bias_w"], np.float32),       # bias_line runs only
                                     "match_ctx": np.array(rec["match_ctx"], np.float32)}
np.savez_compressed(
    out + ".trace.npz",
    pres=np.array(rec["pres"], dtype=float),
    tgt_int=np.array([[t["trial"], t["ctx"], t["ctx_home"], t["tgt"], t["home"], t["rewarded"]] for t in tg], float),
    tgt_match=np.array([[t["match_home"], t["match_other_max"]] for t in tg], float),
    amp_ctx=np.array([t["amp_ctx"] for t in tg], float), amp_other_mean=np.array([t["amp_other_mean"] for t in tg]),
    amp_other_max=np.array([t["amp_other_max"] for t in tg]), amp_fill_mean=np.array([t["amp_fill_mean"] for t in tg]),
    reading=np.array(rec["reading"], np.float32), reading_ctx=np.array(rec["reading_ctx"]),
    meta=np.array([seed, depth, per_combo, n_train, n_eval]),
    match_all=np.array(rec["match_all"], np.float32), match_trial=np.array(rec["match_trial"]),
    roles=np.array(rec["roles"], np.int8), z_eval=np.array(rec["z_eval"], np.complex64),
    m_eval=np.array(rec["m_eval"], np.float32), **line)
print("trace", out + ".trace.npz", "presentations", len(rec["pres"]), "targets", len(tg))
