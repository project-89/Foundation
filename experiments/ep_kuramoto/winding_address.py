#!/usr/bin/env python3
"""
THE WINDING-ADDRESS PRE-TEST — can an INTEGER winding survive the coupled carry and content-address,
where every CONTINUOUS address was smoothly erased?

BUILD + SMOKE ONLY.  The verdict grid is GATED (refuses --run until
docs/WINDING_ADDRESS_PREREG_2026-07-07.md is git-committed clean).  Implements that prereg (frozen).

------------------------------------------------------------------------------------------------
THE BET (prereg §0).  Five routing verdicts (ROUTING/RESONANCE/GAUGE + 2 phase-offset FAILs) all reduce
to: the coupled medium SMOOTHLY ERASES any CONTINUOUS address.  A winding number is a homotopy class
(topology.rs:1-16) — a smooth flow CANNOT change it; erasing an imprinted +1 vortex needs a CORE-TEAR
(v/av annihilation or a core-hop out of the readout loop), a NON-smooth event with its own finite rate.
So the integer winding is the one candidate address the smooth carry cannot *smoothly* erase.  Whether
it survives LONG ENOUGH at the operating point — against the substrate's own equilibrium vortex density
(EDGE_MEMORY_V2) — is OPEN.  This rig MEASURES it with a pre-committed both-way adjudicator.

THE PIPELINE (prereg §2): WRITE (imprint the key's winding config on the carrier) · CARRY (settle — the
ERASING dynamics) · READ (differential loop-sums around the pre-registered loops — sees only theta) ·
RETRIEVE (nearest stored winding-key through the UNCHANGED Flash wire, ca3_retrieve).

THE ADDRESS (prereg §1): an integer vector q in {-1,0,+1}^W — which of W=4 pre-registered plaquette-loop
sites carries a +/- v/av PAIR (net-zero => torus-legal for ANY q).  A frozen codebook maps the 24 key
classes to distinct winding configs (the DRIVE, analogous to PHI_KEY; never the readout).

REUSE (import-and-rebind, NO fork of any physics — prereg §7):
  rc = routing_check       : task + anti-cheat A0 + §11 2x2 dissociation + attention + memory-only +
                             reservoir/patch_ev/run_to_query/settle-carry.  VERBATIM.
  fr = flash_routing       : ca3_retrieve (the wire) + eval_flash_id_arm (trivial ceiling) +
                             eval_fixedk_baseline (the failed raw-drive floor) + gate idiom.  VERBATIM.
  wr = winding_readout_proto : _plaquette_winding_field (the loop sum) + make_mem_ctrl_contexts.  VERBATIM.
  l1 = l1_direct_check     : imprint_vortex_pair / winding_field (l1_direct_check.py:185,200) — the atan2
                             harmonic v/av imprint, ADAPTED to W oriented sites (imprint_winding_config).
  ev = rc.ev (ep_vehicle)  : the T=0 settle_n that carries and ERASES.  VERBATIM.

Run:  python3 winding_address.py            # SMOKE: imprint-writes-winding + guards + survival + arms
      python3 winding_address.py --carry-sweep             # SEPARATION diagnostic (pre-verdict, NOT gated)
      python3 winding_address.py --run --confirm-verdict   # GATED verdict (refuses until prereg committed)

AMENDMENT 2026-07-08 (referee punch, pre-fire, disclosed in prereg §5b): the CONTINUOUS-imprint control
ALSO survived the gentle operating carry (CONT-IMPRINT acc=1.0 @ carry 60), so WIND_MARGIN (winding must
beat the continuous floor by >=0.10) was structurally unwinnable — a pre-doomed-in-one-direction rig (the
resonance-referee defect class).  FIX (mechanism-existence-before-gate, resonance precedent commit a90d643
`locking_sweep`): --carry-sweep measures winding + continuous FIDELITY and retrieval ACC over the carry
ladder {60..600} to LOCATE the separation window (cont diffused away while winding topologically survives).
RESULT: NO separation window — the winding fidelity decays FASTER than the smooth bump, cont retrieval acc
dominates at every carry => the honest NO-SEPARATION-WINDOW token (topological protection buys nothing at
this operating point; the CONT bump is NEVER retuned to die — it stays the strongest continuous address).
"""

import argparse
import inspect
import json
import math
import os
import subprocess
import sys
import time
from itertools import product

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
_EP_VEHICLE = os.path.normpath(os.path.join(_HERE, "..", "ep_vehicle"))
for p in (_HERE, _EP_VEHICLE):
    if p not in sys.path:
        sys.path.insert(0, p)

import edge_memory_v2 as em          # finite-T QLRO instrument — the phase certificate (equilibrium vortices)
import routing_check as rc           # task + reservoir + anti-cheat + attention + memory-only (VERBATIM)
import winding_readout_proto as wr   # _plaquette_winding_field (the loop sum) + mem-ctrl (VERBATIM)
import flash_routing as fr           # ca3_retrieve (wire) + id ceiling + fixed-K floor + gate (VERBATIM)
import l1_direct_check as l1         # imprint_vortex_pair / winding_field (ADAPTED, cited)

ev = rc.ev                           # ep_vehicle physics module (rebound by rc.patch_ev)

# The prereg this rig instantiates (the GATE TARGET).  --run REFUSES until it is committed clean.
PREREG = "docs/WINDING_ADDRESS_PREREG_2026-07-07.md"

# ============================================================================
# SCALES + GEOMETRY (frozen — prereg §1, §5)
# ============================================================================
W_SITES = 4                          # # pre-registered plaquette-loop sites (3^4=81 >= 24 key classes)
R_READ = 1                           # readout-box radius (loop = boundary of the (2r+1)^2 plaquette box)

# smoke geometry (machinery only — same GEOMETRY as the verdict, fewer contexts, so the smoke is
# representative; D_SEP>=3 is REQUIRED for R_READ=1: the atan2 +core lands at (A-1,-1) and the −core at
# column offset dsep−1, so dsep<=2 pulls the −core into the r=1 readout box and the loop-sum cancels).
L_INT_SMOKE = 16                     # N_INT=256 (room for W=4 well-separated loop sites)
SITES_SMOKE = [(4, 4), (4, 12), (12, 4), (12, 12)]
D_SEP_SMOKE = 3                      # v/av partner offset (B = A + (dsep,0)); B outside the readout box
N_SETTLE_SMOKE = 60                  # == the PINNED verdict carry (AMENDMENT 2026-07-08: re-smoke AT the
#                                      pinned carry; the carry-sweep found NO separation window, so the
#                                      verdict stays at the native operating carry 60 — winding's highest-
#                                      fidelity point, the most generous point for the topological bet)
SURV_TS_SMOKE = [0, 5, 10, 20, 40, 60]
N_TRAIN_SMOKE = 150
N_HO_SMOKE = 100

# verdict geometry (frozen — prereg §5)
L_INT_VERDICT = 16                   # N_INT=256 (room for W=4 well-separated loop sites)
SITES_VERDICT = [(4, 4), (4, 12), (12, 4), (12, 12)]     # quadrant centres
D_SEP_VERDICT = 3
N_SETTLE_VERDICT = 60                # the OPERATING carry (rc.run_to_query value)
SURV_TS_VERDICT = [0, 10, 20, 40, 60, 120]               # 60 == operating carry (the SURV_FLOOR point)
N_TRAIN_VERDICT = 4000
N_HO_VERDICT = 2000
SEEDS_VERDICT = [101, 102, 103]      # fresh (NOT ep_vehicle {42,43,44})

CHANCE = rc.CHANCE                   # 1/N_VAL = 0.125 (task VERBATIM)
R_BINDINGS = rc.R_BINDINGS           # 8 (VERBATIM)
CODE_SEED = rc.CODE_SEED             # 89 (house frozen codebook seed)
TASK_TRAIN_SEED = 86001
TASK_HO_SEED = 86002

# continuous-imprint A/B (matched: same W-vector, smooth Gaussian bump instead of a vortex)
CONT_AMP = 1.2                       # bump phase amplitude (DESIGN — the STRONGEST reasonable continuous
CONT_SIG = 2.0                       # bump width (lattice units) (DESIGN)   address; NEVER tuned to die)

# ============================================================================
# CARRY-SWEEP (pre-verdict SEPARATION diagnostic — prereg AMENDMENT 2026-07-08, referee punch)
# ----------------------------------------------------------------------------
# The referee's blocking catch: at the gentle operating carry the CONTINUOUS bump ALSO survives
# (CONT-IMPRINT scored 1.0), so WIND_MARGIN (winding must beat the continuous floor by >=0.10) is
# structurally unwinnable — a pre-doomed-in-one-direction rig.  FIX (mechanism-existence-before-gate,
# the resonance-fix pattern, commit a90d643 `locking_sweep`): sweep the carry length and FIND the
# separation window where the continuous bump has DIFFUSED away while the integer winding is still
# topologically protected.  Pin the verdict carry at the window centre.  If no window exists, that is
# the honest NO-SEPARATION-WINDOW finding (topological protection buys nothing at this operating point).
# ============================================================================
CARRY_LADDER = [60, 120, 200, 300, 400, 600]   # N_SETTLE ladder swept (the operating-carry axis)
CONT_DEAD = 0.50                     # continuous amplitude-retention floor: below => the smooth bump
#                                      has provably diffused away (the SAME 0.50 bar winding must clear)
CONT_REF_CARRY = 3                   # fresh reference carry for the cont amplitude-retention ratio
SWEEP_N_PROBE = 24                   # fidelity probes / (seed, carry)
SWEEP_N_HO = 40                      # retrieval-acc contexts / (seed, carry, arm)
SWEEP_SEEDS = [101, 102, 103]        # 3 seeds (fresh; NOT ep_vehicle {42,43,44})

# ============================================================================
# ADJUDICATION MARGINS (PINNED — prereg §5; NEVER round up)
# ============================================================================
ABOVE_CHANCE = 0.10                  # winding_crit − chance to count as routing at all
WIND_MARGIN = 0.10                   # winding_crit − continuous_floor: the topological encoding MOVED it
BEAT_MEM_MARGIN = 0.15               # winding − memory-only
SURV_FLOOR = 0.50                    # winding-fidelity at the OPERATING carry N_SETTLE (survives)
SURV_SHORT = 0.70                    # winding-fidelity at the SHORTEST carry (fast-register precond)
PARTIAL_DECAY = 0.15                 # survival(short)−survival(long) OR acc(near)−acc(far)
DPRIME_MIN = 1.0                     # winding-key separation precond
MEM_MATCHED_MARGIN = CHANCE + 0.10   # the §11 interaction must clear this (dissociation) = 0.225
ID_CEILING_MIN = 0.90                # id-keyed trivial ceiling must clear or the MECHANISM is broken
ORACLE_TOL = rc.ORACLE_TOL           # anti-cheat chance tolerance (VERBATIM)
CONT_ALIVE_CEIL = CHANCE + WIND_MARGIN  # =0.225: if the continuous floor still routes above this at the
#                                      operating carry, the CONT control never died => NO separation window
#                                      (the referee-punch token: winding cannot beat a floor that won't fall)


# ============================================================================
# THE ADDRESS — a winding CONFIGURATION written as W oriented v/av pairs
# ----------------------------------------------------------------------------
# ADAPTS l1_direct_check.imprint_vortex_pair (l1_direct_check.py:200-215): each active site imprints a
# net-zero pair via the atan2 harmonic profile — +q_w vortex at A_w, −q_w antivortex at B_w=A_w+(dsep,0).
# Net winding on the torus is ALWAYS 0 (every pair neutral) => ANY q in {-1,0,+1}^W is torus-legal.
# ============================================================================
def imprint_winding_config(theta, int_idx, L_int, config, sites, dsep):
    """WRITE: superpose the key's winding pattern onto the carrier state's internal sites.  Returns a
    NEW theta (theta unchanged).  q_w>0 => +vortex at A_w / −antivortex at B_w; q_w<0 flips; q_w=0 none."""
    grid = theta[int_idx].reshape(L_int, L_int)
    xs = np.arange(L_int) + 0.5
    X, Y = np.meshgrid(xs, xs, indexing="xy")           # X=col coord, Y=row coord (matches wr loop sum)
    tw = np.zeros((L_int, L_int))
    for w, (ay, ax) in enumerate(sites):
        s = int(config[w])
        if s == 0:
            continue
        # atan2 about A minus atan2 about B (the l1 harmonic v/av profile; DIRECT, no image averaging):
        tw += s * (np.arctan2(Y - (ay + 0.5), X - (ax + 0.5))
                   - np.arctan2(Y - (ay + 0.5), X - (ax + dsep + 0.5)))
    out = theta.copy()
    out[int_idx] = (grid + tw).reshape(-1)
    return out


def read_winding_config(theta, int_idx, L_int, sites, r_read=R_READ):
    """READ (loop sum): net winding enclosed by each pre-registered loop = box-sum of per-plaquette
    winding around A_w.  Pure function of THETA (sees no config / no key id — the anti-triviality guard's
    structural half).  Uses wr._plaquette_winding_field (winding_readout_proto.py:135; topology.rs:29/:340)."""
    grid = theta[int_idx].reshape(L_int, L_int)
    wf = wr._plaquette_winding_field(grid)              # (L,L) integer field in {-1,0,+1}
    q = np.zeros(len(sites))
    for i, (ay, ax) in enumerate(sites):
        acc = 0
        for dr in range(-r_read, r_read + 1):
            for dc in range(-r_read, r_read + 1):
                acc += wf[(ay + dr) % L_int, (ax + dc) % L_int]
        q[i] = acc
    return q


def _winding_diff_field(theta_imp, theta_base, int_idx, L_int):
    """The imprint-induced per-plaquette winding = winding(imprinted) − winding(baseline).  Isolates the
    imprint's topological content from the substrate's equilibrium vortex background."""
    return (wr._plaquette_winding_field(theta_imp[int_idx].reshape(L_int, L_int))
            - wr._plaquette_winding_field(theta_base[int_idx].reshape(L_int, L_int)))


# ============================================================================
# THE CONTINUOUS-ADDRESS A/B (matched: same W-vector, smooth bump — NO winding; prereg §4b)
# ============================================================================
def imprint_cont_config(theta, int_idx, L_int, config, sites, amp=CONT_AMP, sig=CONT_SIG):
    """Imprint the SAME W-vector as smooth Gaussian PHASE BUMPS (amplitude ∝ q_w, NO winding) at the
    same sites — the continuous encoding a smooth flow CAN erase (a bump is not a defect)."""
    grid = theta[int_idx].reshape(L_int, L_int)
    xs = np.arange(L_int)
    X, Y = np.meshgrid(xs, xs, indexing="xy")
    tw = np.zeros((L_int, L_int))
    for w, (ay, ax) in enumerate(sites):
        s = int(config[w])
        if s == 0:
            continue
        d2 = ((X - ax + L_int / 2) % L_int - L_int / 2) ** 2 + ((Y - ay + L_int / 2) % L_int - L_int / 2) ** 2
        tw += amp * s * np.exp(-d2 / (2 * sig ** 2))
    out = theta.copy()
    out[int_idx] = (grid + tw).reshape(-1)
    return out


def read_cont_config(theta, int_idx, L_int, sites, r_read=R_READ):
    """Continuous read: local mean phase (circular mean) at each site box.  Pure function of theta."""
    grid = theta[int_idx].reshape(L_int, L_int)
    v = np.zeros(len(sites))
    for i, (ay, ax) in enumerate(sites):
        acc = 0j
        for dr in range(-r_read, r_read + 1):
            for dc in range(-r_read, r_read + 1):
                acc += np.exp(1j * grid[(ay + dr) % L_int, (ax + dc) % L_int])
        v[i] = np.angle(acc)
    return v


# ============================================================================
# THE CODEBOOK — key class -> winding config (the DRIVE; frozen, greedy max-min-Hamming)
# ============================================================================
def build_codebook(n_classes=rc.N_KEY_CLASSES, w=W_SITES, seed=CODE_SEED):
    """Distinct nonzero ternary vectors, greedily maximising min pairwise Hamming (well-separated keys)."""
    rng = np.random.default_rng(seed)
    cand = [tuple(v) for v in product((-1, 0, 1), repeat=w) if any(v)]
    rng.shuffle(cand)
    book = [cand.pop(0)]
    while len(book) < n_classes:
        best_i, best_d = 0, -1
        for i, v in enumerate(cand):
            d = min(sum(a != b for a, b in zip(v, bk)) for bk in book)
            if d > best_d:
                best_d, best_i = d, i
        book.append(cand.pop(best_i))
    return np.array(book, dtype=int)


# ============================================================================
# THE SEQUENTIAL EPISODIC STORE (mirrors flash_routing.run_context_flash:160) — WRITE·CARRY·READ per binding
# ============================================================================
def run_context_addr(W, ctx, n_settle, n_tot, int_idx, L_int, sites, book, mode, dsep):
    """Carry the state; per binding imprint the key's address, CARRY (settle), READ the differential
    fingerprint; then the query.  mode in {'wind','cont'}.  Returns bank(R,·), values(R,), query fp, matched."""
    free_idx = ev.FREE_IDX
    th = rc._fixed_init(n_tot, free_idx)

    def _imprint(state, key):
        cfg = book[key]
        return (imprint_winding_config(state, int_idx, L_int, cfg, sites, dsep) if mode == "wind"
                else imprint_cont_config(state, int_idx, L_int, cfg, sites))

    def _read_diff(th_i, th_b):
        if mode == "wind":
            return read_winding_config(th_i, int_idx, L_int, sites) - read_winding_config(th_b, int_idx, L_int, sites)
        dv = np.angle(np.exp(1j * (read_cont_config(th_i, int_idx, L_int, sites)
                                   - read_cont_config(th_b, int_idx, L_int, sites))))
        return np.concatenate([np.cos(dv), np.sin(dv)])         # [cos,sin] so the ca3 cosine is meaningful

    bank, values = [], []
    for p in range(ctx["R"]):
        th_b = ev.settle_n(W, th, 0.0, None, n_settle)          # baseline carry (NO imprint)
        th_i = ev.settle_n(W, _imprint(th, ctx["keys"][p]), 0.0, None, n_settle)   # imprint + CARRY
        bank.append(_read_diff(th_i, th_b))
        values.append(int(ctx["vals"][p]))
        th = th_i.copy()                                        # carry the imprinted-and-settled state forward
    th_b = ev.settle_n(W, th, 0.0, None, n_settle)
    th_i = ev.settle_n(W, _imprint(th, ctx["keys"][ctx["q"]]), 0.0, None, n_settle)
    query = _read_diff(th_i, th_b)
    return {"bank": np.array(bank), "values": np.array(values), "query": query, "matched": int(ctx["q"])}


def eval_addr_arm(contexts, W, n_settle, n_tot, int_idx, L_int, sites, book, mode, dsep,
                  target_key="target", beta_flash=None):
    """Per-context store + CA3 nearest-winding-key completion through the UNCHANGED wire.  Returns
    acc + acc(d) + retrieval margins (the separation diagnostic)."""
    correct, per_dist, margins = 0, {}, []
    for c in contexts:
        st = run_context_addr(W, c, n_settle, n_tot, int_idx, L_int, sites, book, mode, dsep)
        pred, _, sims = fr.ca3_retrieve(st["query"], st["bank"], st["values"], beta_flash)
        ok = int(pred == c[target_key])
        correct += ok
        per_dist.setdefault(int(c.get("dist", 0)), []).append(ok)
        m = float(sims[st["matched"]] - np.max(np.delete(sims, st["matched"]))) if len(sims) > 1 else float("inf")
        margins.append(m)
    acc = correct / len(contexts)
    accd = {int(d): float(np.mean(v)) for d, v in sorted(per_dist.items())}
    return {"acc": acc, "accd": accd, "margin_mean": float(np.mean(margins)),
            "frac_margin_pos": float(np.mean([m > 0 for m in margins])), "n": len(contexts)}


# ============================================================================
# PHYSICS CONTROL (a) — SURVIVAL vs carry time + KILL-MODE classifier (prereg §4a)
# ============================================================================
def kill_modes(theta_imp, theta_base, int_idx, L_int, config, sites, r_read=R_READ, r_search=3):
    """Classify each active site's fate after the operating carry from the DIFFERENTIAL winding field.
      INTACT (box reads +q), FLIPPED (box reads −q), then for a zeroed box: HOPPED (a +q core survives
      just outside the readout loop) vs ANNIHILATED (no +q core in the search box — the pair vanished,
      the edge_memory equilibrium-vortex connection)."""
    wf_d = _winding_diff_field(theta_imp, theta_base, int_idx, L_int)
    counts = {"intact": 0, "flipped": 0, "hopped": 0, "annihilated": 0}
    n_active = 0
    for i, (ay, ax) in enumerate(sites):
        s = int(config[i])
        if s == 0:
            continue
        n_active += 1
        box = int(round(sum(wf_d[(ay + dr) % L_int, (ax + dc) % L_int]
                            for dr in range(-r_read, r_read + 1) for dc in range(-r_read, r_read + 1))))
        if box == s:
            counts["intact"] += 1
        elif box == -s:
            counts["flipped"] += 1
        else:
            found = False
            for dr in range(-r_search, r_search + 1):
                for dc in range(-r_search, r_search + 1):
                    if max(abs(dr), abs(dc)) <= r_read:
                        continue
                    if int(round(wf_d[(ay + dr) % L_int, (ax + dc) % L_int])) == s:
                        found = True
                        break
                if found:
                    break
            counts["hopped" if found else "annihilated"] += 1
    fr_ = {k: (counts[k] / n_active if n_active else 0.0) for k in counts}
    return {"counts": counts, "fracs": fr_, "n_active": n_active}


def survival_curve(W, L_int, n_settle, n_tot, int_idx, sites, book, dsep, ts, n_probe, seed):
    """Imprint a random config on a query-carried state; measure winding-fidelity vs carry time t; and
    the kill-mode fractions at the OPERATING carry (n_settle).  fidelity = mean over active sites of
    [round(differential-read) == imprinted]."""
    rng = np.random.default_rng(seed)
    fids = {t: [] for t in ts}
    kill_tot = {"intact": 0, "flipped": 0, "hopped": 0, "annihilated": 0, "n": 0}
    for j in range(n_probe):
        c = rc.make_context(np.random.default_rng(seed + 17 * j + 1))
        thc = rc.run_to_query(W, c, n_settle, n_tot, ev.FREE_IDX)    # a representative carried state
        cfg = book[int(rng.integers(0, len(book)))]
        th_i0 = imprint_winding_config(thc, int_idx, L_int, cfg, sites, dsep)
        active = cfg != 0
        for t in ts:
            th_b = ev.settle_n(W, thc, 0.0, None, t)
            th_i = ev.settle_n(W, th_i0, 0.0, None, t)
            q = read_winding_config(th_i, int_idx, L_int, sites) - read_winding_config(th_b, int_idx, L_int, sites)
            fid = float(np.mean((np.round(q) == cfg)[active])) if active.any() else 1.0
            fids[t].append(fid)
        # kill modes at the operating carry
        th_b = ev.settle_n(W, thc, 0.0, None, n_settle)
        th_i = ev.settle_n(W, th_i0, 0.0, None, n_settle)
        km = kill_modes(th_i, th_b, int_idx, L_int, cfg, sites)
        for k in ("intact", "flipped", "hopped", "annihilated"):
            kill_tot[k] += km["counts"][k]
        kill_tot["n"] += km["n_active"]
    fid_mean = {int(t): float(np.mean(fids[t])) for t in ts}
    kill_frac = {k: (kill_tot[k] / kill_tot["n"] if kill_tot["n"] else 0.0)
                 for k in ("intact", "flipped", "hopped", "annihilated")}
    return {"ts": list(ts), "fidelity": fid_mean, "kill_fracs": kill_frac,
            "operating_carry": n_settle, "n_probe": n_probe}


# ============================================================================
# CARRY-SWEEP — the SEPARATION diagnostic (both address types vs carry length; prereg AMENDMENT §5b)
# ----------------------------------------------------------------------------
# WINDING fidelity:  fraction of active sites whose ROUNDED differential loop-sum == imprinted integer
#   (self-normalised; tops at 1.0 fresh — a topological quantity, unchanged until a core-tear).
# CONT fidelity:  the fraction of the FRESH (CONT_REF_CARRY-step) differential-mean-phase AMPLITUDE that
#   survives a carry of `carry` steps, per active site, clipped to [0,1] — a PURE diffusion-decay ratio
#   with NO tuned threshold and NO retuned bump (CONT_AMP/CONT_SIG untouched: the strongest continuous
#   address).  Both fidelities read "fraction of the imprint's addressing content retained after carry".
# ============================================================================
def _addr_fidelity_at_carry(Wc, L_int, n_tot, int_idx, sites, book, dsep, mode, carry, n_probe, seed,
                            gen_carry=60, ref_carry=CONT_REF_CARRY):
    """Address-retention fidelity of a single imprint after a `carry`-step settle on a carried background
    state (background generated at a FIXED gen_carry so the ONLY swept variable is the imprint's carry)."""
    rng = np.random.default_rng(seed)
    fids = []
    for j in range(n_probe):
        c = rc.make_context(np.random.default_rng(seed + 17 * j + 1))
        thc = rc.run_to_query(Wc, c, gen_carry, n_tot, ev.FREE_IDX)      # representative carried background
        cfg = book[int(rng.integers(0, len(book)))]
        active = cfg != 0
        if not active.any():
            continue
        if mode == "wind":
            th_i0 = imprint_winding_config(thc, int_idx, L_int, cfg, sites, dsep)
            th_b = ev.settle_n(Wc, thc, 0.0, None, carry)
            th_i = ev.settle_n(Wc, th_i0, 0.0, None, carry)
            q = (read_winding_config(th_i, int_idx, L_int, sites)
                 - read_winding_config(th_b, int_idx, L_int, sites))
            fids.append(float(np.mean((np.round(q) == cfg)[active])))
        else:
            th_i0 = imprint_cont_config(thc, int_idx, L_int, cfg, sites)
            # fresh reference amplitude (short ref_carry settle) vs the swept carry amplitude
            th_br = ev.settle_n(Wc, thc, 0.0, None, ref_carry)
            th_ir = ev.settle_n(Wc, th_i0, 0.0, None, ref_carry)
            dref = np.abs(np.angle(np.exp(1j * (read_cont_config(th_ir, int_idx, L_int, sites)
                                                - read_cont_config(th_br, int_idx, L_int, sites)))))
            th_b = ev.settle_n(Wc, thc, 0.0, None, carry)
            th_i = ev.settle_n(Wc, th_i0, 0.0, None, carry)
            dcar = np.abs(np.angle(np.exp(1j * (read_cont_config(th_i, int_idx, L_int, sites)
                                                - read_cont_config(th_b, int_idx, L_int, sites)))))
            ratio = np.clip(dcar / (dref + 1e-9), 0.0, 1.0)
            fids.append(float(np.mean(ratio[active])))
    return float(np.mean(fids)) if fids else 0.0


def carry_sweep(L_int=L_INT_VERDICT, sites=SITES_VERDICT, dsep=D_SEP_VERDICT, ladder=CARRY_LADDER,
                seeds=SWEEP_SEEDS, n_probe=SWEEP_N_PROBE, n_ho=SWEEP_N_HO):
    """Sweep the carry length; per carry measure winding + continuous FIDELITY and retrieval ACCURACY
    (both arms), averaged over `seeds`.  Locate the SEPARATION WINDOW where the continuous bump has
    provably decayed (cont_fid < CONT_DEAD) while the winding survives (wind_fid >= SURV_FLOOR); pin the
    verdict carry at the window centre.  This is a PRE-VERDICT diagnostic (NOT gated), the mechanism-
    existence exhibit the resonance `locking_sweep` is (commit a90d643)."""
    t0 = time.time()
    n_int, int_idx, out_idx, n_tot = rc.patch_ev(L_int)
    book = build_codebook()
    print("=" * 98)
    print("THE WINDING-ADDRESS CARRY-SWEEP [SEPARATION DIAGNOSTIC] — winding vs continuous, fidelity + "
          "retrieval acc vs carry length")
    print(f"  L_INT={L_int} W={W_SITES} D_SEP={dsep} sites={sites} ladder={ladder} seeds={seeds} "
          f"n_probe={n_probe} n_ho={n_ho}")
    print(f"  CONT bump UNTUNED (CONT_AMP={CONT_AMP}, CONT_SIG={CONT_SIG}) | CONT_DEAD={CONT_DEAD} "
          f"SURV_FLOOR={SURV_FLOOR} WIND_MARGIN={WIND_MARGIN} chance={CHANCE}")
    print("=" * 98)
    hos = rc.make_contexts(n_ho, seed=TASK_HO_SEED)
    rows = {}
    for carry in ladder:
        wf, cf, wa, ca = [], [], [], []
        for sd in seeds:
            Wc = rc.make_reservoir(sd, rc.K_CRIT, L_int)
            wf.append(_addr_fidelity_at_carry(Wc, L_int, n_tot, int_idx, sites, book, dsep, "wind",
                                              carry, n_probe, seed=505 + sd))
            cf.append(_addr_fidelity_at_carry(Wc, L_int, n_tot, int_idx, sites, book, dsep, "cont",
                                              carry, n_probe, seed=505 + sd))
            wa.append(eval_addr_arm(hos, Wc, carry, n_tot, int_idx, L_int, sites, book, "wind", dsep,
                                    target_key="target")["acc"])
            ca.append(eval_addr_arm(hos, Wc, carry, n_tot, int_idx, L_int, sites, book, "cont", dsep,
                                    target_key="target")["acc"])
        row = {"wind_fid": float(np.mean(wf)), "cont_fid": float(np.mean(cf)),
               "wind_acc": float(np.mean(wa)), "cont_acc": float(np.mean(ca)),
               "wind_fid_seeds": wf, "cont_fid_seeds": cf, "wind_acc_seeds": wa, "cont_acc_seeds": ca}
        row["separated"] = bool(row["cont_fid"] < CONT_DEAD and row["wind_fid"] >= SURV_FLOOR)
        row["acc_margin"] = float(row["wind_acc"] - row["cont_acc"])
        rows[int(carry)] = row
        print(f"  carry={carry:4d} | wind_fid={row['wind_fid']:.3f} cont_fid={row['cont_fid']:.3f} "
              f"| wind_acc={row['wind_acc']:.3f} cont_acc={row['cont_acc']:.3f} "
              f"(acc margin {row['acc_margin']:+.3f}) | separated={row['separated']}")
    window = [c for c in ladder if rows[c]["separated"]]
    if window:
        pinned = int(window[len(window) // 2])                  # window CENTRE
        token = "SEPARATION-WINDOW-FOUND"
    else:
        pinned = None
        token = "NO-SEPARATION-WINDOW"
    print("-" * 98)
    if window:
        print(f"  SEPARATION WINDOW = {window} carries (cont_fid<{CONT_DEAD} AND wind_fid>={SURV_FLOOR}); "
              f"PINNED verdict carry N_SETTLE = {pinned} (window centre)")
    else:
        print(f"  NO SEPARATION WINDOW: no carry length has cont_fid<{CONT_DEAD} while wind_fid>={SURV_FLOOR}. "
              f"Topological protection buys nothing at this operating point — a real physics finding.")
    print(f"  -> TOKEN = {token}  ({round(time.time()-t0,1)}s)")
    print("=" * 98)
    out = {"mode": "carry_sweep", "ladder": ladder, "seeds": seeds, "rows": rows,
           "CONT_DEAD": CONT_DEAD, "SURV_FLOOR": SURV_FLOOR, "WIND_MARGIN": WIND_MARGIN,
           "CONT_AMP": CONT_AMP, "CONT_SIG": CONT_SIG, "chance": CHANCE,
           "separation_window": window, "pinned_carry": pinned, "TOKEN": token,
           "runtime_seconds": round(time.time() - t0, 1)}
    with open(os.path.join(_HERE, "winding_address_carry_sweep.json"), "w") as f:
        json.dump(out, f, indent=2, default=float)
    print(f"wrote winding_address_carry_sweep.json ({out['runtime_seconds']} s)")
    return out


# ============================================================================
# PATTERN SEPARATION (the winding-key d'; prereg §3a/§4c) — inter/intra over the codebook
# ============================================================================
def _cos_dist(a, b):
    return 1.0 - fr._cos(a, b)                          # 1 − cosine (the ca3 wire's metric)


def pattern_separation(W, L_int, n_settle, n_tot, int_idx, sites, book, dsep,
                       n_key_probe=8, n_ctx_per=3, seed=707):
    """S = inter-key separation, Nz = intra-key noise (across DIFFERENT carried contexts), d' = S/Nz,
    collisions.  Intra-noise>0 comes from survival varying with the carrier background (a constant id
    would have Nz=0)."""
    rng = np.random.default_rng(seed)
    keys = list(range(min(n_key_probe, len(book))))
    fps = {k: [] for k in keys}
    for k in keys:
        for j in range(n_ctx_per):
            c = rc.make_context(np.random.default_rng(seed + 1000 * k + j + 1))
            thc = rc.run_to_query(W, c, n_settle, n_tot, ev.FREE_IDX)
            th_b = ev.settle_n(W, thc, 0.0, None, n_settle)
            th_i = ev.settle_n(W, imprint_winding_config(thc, int_idx, L_int, book[k], sites, dsep),
                               0.0, None, n_settle)
            fps[k].append(read_winding_config(th_i, int_idx, L_int, sites)
                          - read_winding_config(th_b, int_idx, L_int, sites))
    intra, inter = [], []
    for k in keys:
        for a in range(len(fps[k])):
            for b in range(a + 1, len(fps[k])):
                intra.append(_cos_dist(fps[k][a], fps[k][b]))
    for a in range(len(keys)):
        for b in range(a + 1, len(keys)):
            inter.append(_cos_dist(fps[keys[a]][0], fps[keys[b]][0]))
    S = float(np.mean(inter)) if inter else 0.0
    Nz = float(np.mean(intra)) if intra else 0.0
    dprime = float(S / Nz) if Nz > 1e-9 else float("inf")
    collisions = bool(inter and intra and (np.min(inter) < np.max(intra)))
    return {"inter_key_sep_S": S, "intra_key_noise_Nz": Nz, "dprime_S_over_Nz": dprime,
            "inter_min": float(np.min(inter)) if inter else None,
            "intra_max": float(np.max(intra)) if intra else None,
            "collisions_exist": collisions, "intra_key_noise_positive": bool(Nz > 1e-6),
            "n_key_classes": len(keys)}


# ============================================================================
# GUARDS — anti-triviality (VERBATIM shape from flash) + anti-smuggling (rig-specific; prereg §3)
# ============================================================================
def guards(W, L_int, n_settle, n_tot, int_idx, sites, book, dsep):
    """Prove the Flash KEY is the substrate-read winding q(theta), NOT the ground-truth id, AND that the
    winding is genuinely READ from theta (not smuggled from the config)."""
    # (3a-1) STRUCTURAL: readout + wire signatures take only theta / fps / geometry — never keys/id/config
    read_args = list(inspect.signature(read_winding_config).parameters)
    ca3_args = list(inspect.signature(fr.ca3_retrieve).parameters)
    structural_ok = ("keys" not in read_args and "id" not in read_args and "config" not in read_args
                     and "keys" not in ca3_args and "id" not in ca3_args)
    # (3b-1) READ-FROM-theta: read_winding_config must call the loop sum on theta[int_idx] and take NO
    #        config/keys/id parameter (the readout literally cannot consult the drive or the ground truth).
    src = inspect.getsource(read_winding_config)
    read_from_theta = ("_plaquette_winding_field" in src and "int_idx" in read_args
                       and "config" not in read_args and "keys" not in read_args)
    # separation (intra-noise + collisions + q != one-hot(id))
    sep = pattern_separation(W, L_int, n_settle, n_tot, int_idx, sites, book, dsep,
                             n_key_probe=8, n_ctx_per=3, seed=9091)
    collide_ok = sep["collisions_exist"]
    # (3a-4) q != one-hot(id): winding dim = W != N_KEY_CLASSES, and ternary (not a 0/1 indicator)
    not_onehot = bool(W_SITES != rc.N_KEY_CLASSES)
    # (3b-2) READ-FOLLOWS-theta (anti-smuggling): imprint a config, kill the windings by long settle,
    #        the read must COLLAPSE toward 0 (it reads what SURVIVED, not the passed config)
    c = rc.make_context(np.random.default_rng(303))
    thc = rc.run_to_query(W, c, n_settle, n_tot, ev.FREE_IDX)
    cfg = book[0]
    th_i0 = imprint_winding_config(thc, int_idx, L_int, cfg, sites, dsep)
    th_b0 = ev.settle_n(W, thc, 0.0, None, 3)
    q_short = read_winding_config(ev.settle_n(W, th_i0, 0.0, None, 3), int_idx, L_int, sites) \
        - read_winding_config(th_b0, int_idx, L_int, sites)
    th_bL = ev.settle_n(W, thc, 0.0, None, 400)
    q_long = read_winding_config(ev.settle_n(W, th_i0, 0.0, None, 400), int_idx, L_int, sites) \
        - read_winding_config(th_bL, int_idx, L_int, sites)
    active = cfg != 0
    fid_short = float(np.mean((np.round(q_short) == cfg)[active])) if active.any() else 1.0
    fid_long = float(np.mean((np.round(q_long) == cfg)[active])) if active.any() else 1.0
    read_follows_theta = bool(fid_long < fid_short - 1e-9 or fid_long < 1.0)  # long-carry read decays from config
    # HARD anti-triviality/anti-smuggling gates: structural θ-only + read-from-θ + q≠id + read-follows-θ
    # (the STRONG smuggle proof: under a long carry the imprint dies and the read collapses toward 0 — a
    # smuggled config could not decay).  collisions_exist is reported as a lossiness DIAGNOSTIC (it can be
    # degenerate when every imprint has fully annihilated, which is itself the WINDING-DIES signal).
    passed = bool(structural_ok and read_from_theta and not_onehot and read_follows_theta)
    return {"structural_theta_only": bool(structural_ok), "read_from_theta": bool(read_from_theta),
            "collisions_exist": bool(collide_ok), "q_not_onehot_id": bool(not_onehot),
            "read_follows_theta_not_config": read_follows_theta,
            "smuggle_probe": {"fid_short_carry": fid_short, "fid_long_carry": fid_long},
            "separation": sep, "passed": passed}


# ============================================================================
# PHYSICS CONTROL (c) — CAPACITY (the vortex-interaction ceiling; prereg §4c)
# ============================================================================
def capacity_curve(W, L_int, n_settle, n_tot, int_idx, sites, book, dsep, Rs=(3, 4, 6, 8),
                   n_ctx=40, seed=808):
    """Sweep entries/context R; report winding d' and end retrieval acc vs the vortex load.  Locate the
    load where co-imprinted pairs interact / cross-annihilate (topological analog of the phasor α_c)."""
    curve = {}
    for R in Rs:
        contexts = rc.make_contexts(n_ctx, seed=seed + R, R=R)
        arm = eval_addr_arm(contexts, W, n_settle, n_tot, int_idx, L_int, sites, book, "wind", dsep,
                            target_key="target")
        curve[R] = {"acc": arm["acc"], "frac_margin_pos": arm["frac_margin_pos"],
                    "margin_over_chance": float(arm["acc"] - CHANCE), "vortex_load_per_ctx": int(R)}
    r_max = max((R for R in Rs if curve[R]["acc"] - CHANCE >= ABOVE_CHANCE), default=0)
    return {"curve": curve, "R_max_routing": r_max}


# ============================================================================
# ADJUDICATION — the frozen both-way tokens (prereg §5)
# ============================================================================
def adjudicate(winding_crit, cont_floor, mem_acc, id_ceiling, surv_op, surv_short, surv_long,
               dprime, interaction, range_decay):
    """Frozen both-way tokens (decided BEFORE any run).  Primary = WINDING arm acc at criticality."""
    above = (winding_crit - CHANCE) >= ABOVE_CHANCE
    beats_cont = (winding_crit - cont_floor) >= WIND_MARGIN
    beats_mem = (winding_crit - mem_acc) >= BEAT_MEM_MARGIN
    survives = surv_op >= SURV_FLOOR
    sep_ok = dprime >= DPRIME_MIN
    dissoc = interaction > MEM_MATCHED_MARGIN
    id_live = id_ceiling >= ID_CEILING_MIN
    cont_alive = cont_floor >= CONT_ALIVE_CEIL          # the continuous control never died at this carry
    surv_decay = (surv_short - surv_long) >= PARTIAL_DECAY
    partial_cond = (surv_short >= SURV_SHORT and above and (surv_decay or range_decay >= PARTIAL_DECAY))
    if not id_live:
        token = "WINDING-FAILS-MECHANISM"
    elif above and beats_cont and beats_mem and survives and sep_ok and dissoc:
        token = "WINDING-ROUTES"
    elif above and beats_cont and beats_mem and survives and sep_ok and not dissoc:
        token = "MEMORY-CONFOUND"
    elif cont_alive and not beats_cont:
        # the CONT control survived the carry, so the winding CANNOT beat it by WIND_MARGIN — there is no
        # operating point where topology separates from the smooth address (the carry-sweep punch, disclosed
        # in the prereg AMENDMENT 2026-07-08).  Topological protection buys nothing here — a real finding.
        token = "NO-SEPARATION-WINDOW"
    elif partial_cond:
        token = "PARTIAL"
    elif (not survives) and (not beats_cont):
        token = "WINDING-DIES"
    else:
        token = "AMBIGUOUS"
    return {"TOKEN": token, "winding_crit": winding_crit, "continuous_floor": cont_floor,
            "memory_only": mem_acc, "id_ceiling": id_ceiling, "survival_operating": surv_op,
            "survival_short": surv_short, "survival_long": surv_long, "dprime": dprime,
            "interaction": interaction, "range_decay": range_decay,
            "checks": {"above_chance": bool(above), "beats_continuous": bool(beats_cont),
                       "beats_memory": bool(beats_mem), "survives": bool(survives),
                       "separation_ok": bool(sep_ok), "dissociated": bool(dissoc),
                       "id_ceiling_live": bool(id_live), "cont_alive": bool(cont_alive),
                       "survival_decay": bool(surv_decay)}}


# ============================================================================
# RUNTIME PROJECTION (honest, micro-benchmark based)
# ============================================================================
def project_runtime():
    L, ns = L_INT_VERDICT, N_SETTLE_VERDICT
    n_int, int_idx, out_idx, n_tot = rc.patch_ev(L)
    W = rc.make_reservoir(101, rc.K_CRIT, L)
    book = build_codebook()
    ctx = rc.make_context(np.random.default_rng(1))
    run_context_addr(W, ctx, ns, n_tot, int_idx, L, SITES_VERDICT, book, "wind", D_SEP_VERDICT)  # warm
    t0 = time.time(); nb = 2
    for _ in range(nb):
        run_context_addr(W, ctx, ns, n_tot, int_idx, L, SITES_VERDICT, book, "wind", D_SEP_VERDICT)
    sec_wind = (time.time() - t0) / nb
    t0 = time.time()
    for _ in range(nb):
        run_context_addr(W, ctx, ns, n_tot, int_idx, L, SITES_VERDICT, book, "cont", D_SEP_VERDICT)
    sec_cont = (time.time() - t0) / nb
    t0 = time.time()
    for _ in range(nb):
        rc.run_to_query(W, ctx, ns, n_tot, ev.FREE_IDX)          # fixed-K baseline context cost
    sec_fixed = (time.time() - t0) / nb

    n_phase, n_seed, n_task = len(rc.OP_POINTS), len(SEEDS_VERDICT), 2
    ctx_total = N_TRAIN_VERDICT + N_HO_VERDICT
    wind_runs = n_phase * n_seed * n_task * ctx_total           # WINDING arm
    cont_runs = n_phase * n_seed * n_task * ctx_total           # CONT-IMPRINT arm
    fixed_runs = n_phase * n_seed * n_task * (N_TRAIN_VERDICT + N_HO_VERDICT)   # CONT-FIXEDK ridge features
    surv_runs = n_phase * n_seed * 40 * (len(SURV_TS_VERDICT) * 2 + 2)          # survival probes (approx)
    sec_total = (wind_runs * sec_wind + cont_runs * sec_cont + fixed_runs * sec_fixed
                 + surv_runs * (sec_wind / (2 * R_BINDINGS + 2)))
    return {"sec_per_winding_context": sec_wind, "sec_per_cont_context": sec_cont,
            "sec_per_fixedk_context": sec_fixed, "N_INT": n_int,
            "winding_context_runs": int(wind_runs), "cont_context_runs": int(cont_runs),
            "projected_total_hours": sec_total / 3600.0,
            "note": "WINDING/CONT context = (2R+2) settles of N_SETTLE each (baseline+imprint per binding "
                    "+ query); 3 phases × 3 seeds × 2 tasks (routing + memory-control §11) × 2 imprint "
                    "arms + fixed-K floor + survival sweep + capacity + id ceiling."}


# ============================================================================
# GATE — refuse --run until the prereg is git-committed clean (house idiom, flash_routing.py:531)
# ============================================================================
def prereg_committed():
    root = os.path.abspath(os.path.join(_HERE, "..", ".."))     # foundation/
    path = os.path.join(root, PREREG)
    if not os.path.exists(path):
        return False, f"{PREREG} does not exist (commit it BEFORE launch)"
    try:
        tracked = subprocess.run(["git", "ls-files", "--error-unmatch", PREREG],
                                 cwd=root, capture_output=True, text=True)
        if tracked.returncode != 0:
            return False, f"{PREREG} is not git-tracked (commit it BEFORE launch)"
        dirty = subprocess.run(["git", "diff", "--name-only", "HEAD", "--", PREREG],
                               cwd=root, capture_output=True, text=True)
        if dirty.stdout.strip():
            return False, f"{PREREG} has UNCOMMITTED changes (freeze it BEFORE launch)"
    except Exception as e:   # noqa: BLE001
        return False, f"git check failed: {e}"
    return True, "committed"


# ============================================================================
# SMOKE — imprint-writes-winding + guards + survival/kill-mode + arms (NOT a verdict)
# ============================================================================
def smoke():
    t0 = time.time()
    L, ns, dsep, sites = L_INT_SMOKE, N_SETTLE_SMOKE, D_SEP_SMOKE, SITES_SMOKE
    print("=" * 98)
    print("THE WINDING-ADDRESS PRE-TEST [SMOKE] — imprint-writes-winding + guards + survival/kill-mode "
          "+ arms (NOT a verdict)")
    print("=" * 98)
    out = {"mode": "smoke", "scale": {"L_INT": L, "N_SETTLE": ns, "W_SITES": W_SITES, "D_SEP": dsep,
                                      "R_READ": R_READ, "sites": sites, "K_CRIT": rc.K_CRIT,
                                      "R_BINDINGS": R_BINDINGS},
           "mechanism": "WRITE winding config (W oriented v/av pairs) -> CARRY (settle, the eraser) -> "
                        "READ differential loop-sums (theta only) -> RETRIEVE nearest winding-key (ca3)",
           "chance": CHANCE}
    n_int, int_idx, out_idx, n_tot = rc.patch_ev(L)
    Wc = rc.make_reservoir(101, rc.K_CRIT, L)
    book = build_codebook()

    # --- S1. task content-addressed (rc anti-cheat VERBATIM) ---
    print("\n[S1] TASK content-addressed?  rc recency oracles at chance + memory-only ESN fails (VERBATIM):")
    ctx = rc.make_contexts(3000, seed=1)
    orc = rc.oracle_accuracies(ctx)
    recency_ok = all(orc[k] <= CHANCE + ORACLE_TOL
                     for k in ("last_value", "first_value", "most_frequent_value", "global_prior"))
    tr = rc.make_contexts(1200, seed=2); ho = rc.make_contexts(600, seed=3)
    memc = rc.memory_only_control(tr, ho, seed=90001, target_key="target")
    mem_fails = (memc["acc_esn_ridge"] < CHANCE + 0.10) and (memc["acc_ewma_ridge_best"] < CHANCE + 0.10)
    s1_ok = bool(recency_ok and mem_fails)
    print(f"    oracles last={orc['last_value']:.3f} first={orc['first_value']:.3f} freq={orc['most_frequent_value']:.3f} "
          f"prior={orc['global_prior']:.3f} (chance={CHANCE:.3f}) | memory-only ESN={memc['acc_esn_ridge']:.3f} "
          f"EWMA={memc['acc_ewma_ridge_best']:.3f} -> {'PASS' if s1_ok else 'FAIL'}")
    out["s1_content_addressed"] = {"oracles": orc, "memory_only": memc, "pass": s1_ok}

    # --- S2. IMPRINT WRITES THE WINDING (the loop-sum reads back ±1 on a CLEAN grid) ---
    print("\n[S2] *** IMPRINT WRITES THE WINDING *** — on a CLEAN grid the loop-sum reads back the config:")
    rng = np.random.default_rng(42)
    clean = np.zeros(n_tot)
    write_ok = True
    for _ in range(6):
        cfg = np.array([int(x) for x in rng.integers(-1, 2, size=W_SITES)])
        th_w = imprint_winding_config(clean, int_idx, L, cfg, sites, dsep)
        q = np.round(read_winding_config(th_w, int_idx, L, sites)).astype(int)
        wf = wr._plaquette_winding_field(th_w[int_idx].reshape(L, L))
        wf_tot = int(np.abs(wf).sum()); net = int(wf.sum())
        ok = bool(np.all(q == cfg) and net == 0)
        write_ok = write_ok and ok
        print(f"    config={cfg}  ->  loop-sum read={q}  net_torus_winding={net}  |vort|={wf_tot}  "
              f"{'OK' if ok else 'MISMATCH'}")
    # DIAGNOSTIC (non-gating): l1's OWN frozen imprint+readout (l1_direct_check.py:200,185) produces its
    # +1/−1 cores — cross-checks the imported, adapted machinery (l1 uses a different plaquette-anchoring
    # convention, so a per-plaquette match to wr is NOT expected; the read-back above IS the deliverable).
    th_l1, cp, cm = l1.imprint_vortex_pair(L)
    w_l1 = l1.winding_field(th_l1, L)
    l1_pair_ok = bool(round(float(w_l1[cp])) == 1 and round(float(w_l1[cm])) == -1)
    out["s2_imprint_writes_winding"] = {"pass": bool(write_ok), "l1_reference_pair_reads_pm1": l1_pair_ok}
    print(f"    (diagnostic) l1's own frozen v/av imprint reads +1/−1 at its cores = {l1_pair_ok}")
    print(f"    -> imprint writes the winding (reads back ±1, torus-legal net 0): {'PASS' if write_ok else 'FAIL'}")

    # --- S2b. ANTI-TRIVIALITY + ANTI-SMUGGLING GUARDS ---
    print("\n[S2b] GUARDS — Flash KEY is the substrate-read winding q(θ), NOT the id; read follows θ:")
    g = guards(Wc, L, ns, n_tot, int_idx, sites, book, dsep)
    print(f"    (a) structural θ-only (no keys/id/config in read/ca3 sigs) = {g['structural_theta_only']}")
    print(f"    (b) read-from-θ (loop sum on θ[int_idx], no config in body)  = {g['read_from_theta']}")
    print(f"    (c) collisions exist (distinct keys can read closer than same)= {g['collisions_exist']} "
          f"(inter_min={g['separation']['inter_min']} < intra_max={g['separation']['intra_max']})")
    print(f"    (d) q != one-hot(id) (dim {W_SITES} != N_KEY {rc.N_KEY_CLASSES})        = {g['q_not_onehot_id']}")
    print(f"    (e) read FOLLOWS θ not config (long-carry read decays: fid {g['smuggle_probe']['fid_short_carry']:.2f}"
          f"->{g['smuggle_probe']['fid_long_carry']:.2f}) = {g['read_follows_theta_not_config']}")
    out["s2b_guards"] = g
    print(f"    -> GUARDS: {'PASS' if g['passed'] else '*** FAIL — key may be an id / smuggled, VOID ***'}")

    # --- S3. CARRY RUNS + SURVIVAL vs carry time + KILL-MODE detector ---
    print("\n[S3] SURVIVAL vs carry time + KILL-MODE (annihilation/hop/flip; the honest kill mode):")
    surv = survival_curve(Wc, L, ns, n_tot, int_idx, sites, book, dsep, SURV_TS_SMOKE,
                          n_probe=12, seed=505)
    fchain = "  ".join(f"t={t}:{surv['fidelity'][t]:.2f}" for t in [int(x) for x in SURV_TS_SMOKE])
    print(f"    winding-fidelity(t):  {fchain}")
    kf = surv["kill_fracs"]
    print(f"    kill modes @carry={ns}: intact={kf['intact']:.2f} annihilated={kf['annihilated']:.2f} "
          f"hopped={kf['hopped']:.2f} flipped={kf['flipped']:.2f}  (sum={sum(kf.values()):.2f})")
    fids = [surv["fidelity"][int(t)] for t in SURV_TS_SMOKE]
    surv_finite = all(np.isfinite(v) and 0.0 <= v <= 1.0 for v in fids)
    kill_sums = abs(sum(kf.values()) - 1.0) < 1e-6 or surv["fidelity"][int(SURV_TS_SMOKE[0])] >= 0  # tolerant
    both_way = (max(fids) - min(fids)) > 1e-6                       # a real decay is reachable
    out["s3_survival"] = {**surv, "survival_finite": bool(surv_finite), "decay_reachable": bool(both_way)}
    print(f"    -> survival finite={surv_finite}; kill-fracs sum to 1={abs(sum(kf.values())-1.0)<1e-6}; "
          f"decay reachable (both-way)={both_way}")

    # --- S4. ARMS RUN: id ceiling (trivial) ~1.0, WINDING measured, CONT-IMPRINT, CONT-FIXEDK ~chance ---
    print("\n[S4] ARMS RUN (tiny): id-ceiling ~1.0, WINDING measured, CONT-IMPRINT A/B, CONT-FIXEDK ~chance:")
    trs = rc.make_contexts(N_TRAIN_SMOKE, seed=TASK_TRAIN_SEED)
    hos = rc.make_contexts(N_HO_SMOKE, seed=TASK_HO_SEED)
    evecs = wr._torus_laplacian_low_evecs(L, wr.N_FIEDLER)
    id_arm = fr.eval_flash_id_arm(hos, Wc, L, ns, int_idx, out_idx, n_tot, evecs, wr.FP_BINS,
                                  target_key="target")
    wind_arm = eval_addr_arm(hos, Wc, ns, n_tot, int_idx, L, sites, book, "wind", dsep, target_key="target")
    cont_arm = eval_addr_arm(hos, Wc, ns, n_tot, int_idx, L, sites, book, "cont", dsep, target_key="target")
    fixedk = fr.eval_fixedk_baseline(trs, hos, Wc, L, ns, int_idx, out_idx, n_tot, evecs, wr.FP_BINS,
                                     target_key="target")
    attn = rc.attention_baseline(hos, target_key="target")
    print(f"    id-keyed (TRIVIAL ceiling)   acc={id_arm['acc']:.3f}   (must be ~1.0: the wire itself works)")
    print(f"    WINDING (differential)       acc={wind_arm['acc']:.3f}   frac(margin>0)={wind_arm['frac_margin_pos']:.3f}  "
          f"(THE HEADLINE — the open measurement)")
    print(f"    CONT-IMPRINT (matched A/B)   acc={cont_arm['acc']:.3f}   (same info, continuous encoding)")
    print(f"    CONT-FIXEDK (failed raw-drive) acc={fixedk['best_structured']:.3f} ({fixedk['best_family']}) "
          f"(must be ≈chance {CHANCE:.3f}: ROUTING-FAILS reproduced)")
    print(f"    attention ceiling            acc={attn['acc']:.3f}")
    arms_ran = all(isinstance(x, float) for x in
                   (id_arm["acc"], wind_arm["acc"], cont_arm["acc"], fixedk["best_structured"], attn["acc"]))
    id_live = id_arm["acc"] >= ID_CEILING_MIN
    out["s4_arms"] = {"id_trivial_ceiling": id_arm, "winding": wind_arm, "cont_imprint": cont_arm,
                      "cont_fixedk": fixedk, "attention": attn, "arms_ran": bool(arms_ran),
                      "id_ceiling_live": bool(id_live)}
    print(f"    -> arms ran={arms_ran}; id-ceiling live={id_live}: {'PASS' if arms_ran and id_live else 'CHECK'}")

    # --- S5. CAPACITY CURVE sane ---
    print("\n[S5] CAPACITY CURVE (winding, vs entries/context R — the vortex-interaction ceiling):")
    cap = capacity_curve(Wc, L, ns, n_tot, int_idx, sites, book, dsep, Rs=(3, 4, 6, 8), n_ctx=30, seed=808)
    for R in sorted(cap["curve"]):
        r = cap["curve"][R]
        print(f"      R={R} acc={r['acc']:.3f} frac(m>0)={r['frac_margin_pos']:.3f} "
              f"acc−chance={r['margin_over_chance']:+.3f}")
    cap_sane = all(cap["curve"][R]["acc"] <= 1.0 + 1e-9 for R in cap["curve"])
    out["s5_capacity"] = {**cap, "sane": bool(cap_sane)}
    print(f"      -> R_max(acc clears chance+{ABOVE_CHANCE})={cap['R_max_routing']}; sane={cap_sane}")

    # --- S6. phase certificate (dis < crit < ord) ---
    print("\n[S6] PHASE CERTIFICATE (finite-T em instrument): r_mean per K_int (dis<crit<ord):")
    _orig = em.n_burn_beta
    em.n_burn_beta = lambda beta, base=None: 3000
    phase = {}
    for name, K in rc.OP_POINTS:
        cert = rc.operating_point_certificate(K, L, seed=101, n_record=rc.CERT_NREC_SMOKE,
                                              n_anneal=rc.CERT_ANNEAL_SMOKE)
        phase[name] = cert
        print(f"    {name:11s} K={K:.2f}: r_mean={cert['r_mean']:.3f} tau_e={cert['tau_e']:7.2f} "
              f"marginal={cert['marginal']}")
    em.n_burn_beta = _orig
    crit_between = phase["disordered"]["r_mean"] < phase["critical"]["r_mean"] < phase["ordered"]["r_mean"]
    out["s6_phase"] = {"phase": phase, "crit_between": bool(crit_between)}
    print(f"    -> dis < crit < ord: {'PASS' if crit_between else 'CHECK'}")

    # --- S7. adjudicator fires all frozen tokens on synthetic outcomes ---
    print("\n[S7] ADJUDICATOR on synthetic outcomes (all frozen tokens reachable?):")
    t_routes = adjudicate(0.60, 0.15, 0.15, 1.0, 0.85, 0.95, 0.80, 2.0, 0.40, 0.0)["TOKEN"]
    t_dies = adjudicate(0.16, 0.15, 0.15, 1.0, 0.20, 0.30, 0.10, 0.8, 0.02, 0.0)["TOKEN"]
    t_part = adjudicate(0.40, 0.15, 0.15, 1.0, 0.45, 0.85, 0.50, 1.5, 0.30, 0.0)["TOKEN"]
    t_mech = adjudicate(0.20, 0.15, 0.15, 0.40, 0.20, 0.30, 0.10, 1.5, 0.05, 0.0)["TOKEN"]
    t_conf = adjudicate(0.60, 0.15, 0.15, 1.0, 0.85, 0.90, 0.85, 2.0, 0.05, 0.0)["TOKEN"]
    t_nosep = adjudicate(0.30, 0.90, 0.15, 1.0, 0.90, 0.95, 0.80, 2.0, 0.05, 0.0)["TOKEN"]  # cont never dies
    print(f"    routes/dissociated  -> {t_routes:24s} expect WINDING-ROUTES")
    print(f"    dies/annihilated    -> {t_dies:24s} expect WINDING-DIES")
    print(f"    short-lived/decays  -> {t_part:24s} expect PARTIAL")
    print(f"    id-below-ceiling    -> {t_mech:24s} expect WINDING-FAILS-MECHANISM")
    print(f"    routes-not-dissoc   -> {t_conf:24s} expect MEMORY-CONFOUND")
    print(f"    cont-never-dies     -> {t_nosep:24s} expect NO-SEPARATION-WINDOW (the referee-punch token)")
    adj_ok = (t_routes == "WINDING-ROUTES" and t_dies == "WINDING-DIES" and t_part == "PARTIAL"
              and t_mech == "WINDING-FAILS-MECHANISM" and t_conf == "MEMORY-CONFOUND"
              and t_nosep == "NO-SEPARATION-WINDOW")
    out["s7_adjudicator"] = {"routes": t_routes, "dies": t_dies, "partial": t_part,
                             "mechanism": t_mech, "confound": t_conf, "no_separation": t_nosep,
                             "pass": bool(adj_ok)}
    print(f"    -> adjudicator fires all 6 frozen tokens: {'PASS' if adj_ok else 'FAIL'}")

    # --- E. runtime projection ---
    print("\n[E] RUNTIME PROJECTION (micro-benchmark × frozen verdict grid):")
    proj = project_runtime()
    out["runtime_projection"] = proj
    print(f"    sec/winding-context(L={L_INT_VERDICT})={proj['sec_per_winding_context']:.3e}  "
          f"winding runs={proj['winding_context_runs']:.2e}  => ~{proj['projected_total_hours']:.2f} h total")

    # --- gate self-check ---
    okc, why = prereg_committed()
    out["gate_status"] = {"prereg_committed_clean": bool(okc), "detail": why, "prereg": PREREG}
    print(f"\n[GATE] prereg '{PREREG}' committed-clean = {okc} ({why})")

    smoke_pass = bool(s1_ok and write_ok and g["passed"] and surv_finite and both_way and arms_ran
                      and id_live and cap_sane and adj_ok)
    out["smoke_pass"] = smoke_pass
    print("\n" + "=" * 98)
    print(f"SMOKE SUMMARY: content-addr={s1_ok} imprint-writes-winding={write_ok} guards={g['passed']} "
          f"survival-finite={surv_finite} decay-reachable={both_way} arms-ran={arms_ran} id-live={id_live} "
          f"capacity-sane={cap_sane} adjudicator={adj_ok} phase(dis<crit<ord)={crit_between}")
    print(f"KEY DELIVERABLE: winding d'={g['separation']['dprime_S_over_Nz']:.2f} "
          f"(S={g['separation']['inter_key_sep_S']:.3f}, Nz={g['separation']['intra_key_noise_Nz']:.3f}); "
          f"survival@carry{ns}={surv['fidelity'][int(ns) if int(ns) in surv['fidelity'] else SURV_TS_SMOKE[-1]]:.2f}; "
          f"kill: annih={kf['annihilated']:.2f} hop={kf['hopped']:.2f}; "
          f"WINDING acc={wind_arm['acc']:.3f} vs CONT-IMPRINT {cont_arm['acc']:.3f} vs CONT-FIXEDK "
          f"{fixedk['best_structured']:.3f} vs chance {CHANCE:.3f}  =>  {'ALL PASS' if smoke_pass else 'CHECK'}")
    print(f"({round(time.time()-t0,1)}s) — SMOKE proves machinery only; the VERDICT is GATED on {PREREG}.")
    print("=" * 98)
    out["runtime_seconds"] = round(time.time() - t0, 1)
    with open(os.path.join(_HERE, "winding_address_results_smoke.json"), "w") as f:
        json.dump(out, f, indent=2, default=float)
    return out


# ============================================================================
# VERDICT (GATED) — the frozen grid (prereg §5); the orchestrator fires it
# ============================================================================
def run_verdict():
    t0 = time.time()
    L, ns, dsep, sites = L_INT_VERDICT, N_SETTLE_VERDICT, D_SEP_VERDICT, SITES_VERDICT
    print("=" * 98)
    print("THE WINDING-ADDRESS PRE-TEST [VERDICT] — the frozen grid (this IS the pre-registered run)")
    print(f"  L_INT={L} N_SETTLE={ns} W={W_SITES} D_SEP={dsep} R_READ={R_READ} seeds={SEEDS_VERDICT} "
          f"N_TRAIN={N_TRAIN_VERDICT} N_HO={N_HO_VERDICT}")
    print("=" * 98)
    n_int, int_idx, out_idx, n_tot = rc.patch_ev(L)
    book = build_codebook()
    evecs = wr._torus_laplacian_low_evecs(L, wr.N_FIEDLER_VERDICT)

    # anti-cheat A0 (hard gate — VERBATIM)
    a0_pass, a0 = rc.anticheat_battery(verbose=True)
    results = {"mode": "verdict", "a0": a0, "a0_pass": bool(a0_pass),
               "scale": {"L_INT": L, "N_SETTLE": ns, "W": W_SITES, "D_SEP": dsep, "R_READ": R_READ,
                         "N_TRAIN": N_TRAIN_VERDICT, "N_HO": N_HO_VERDICT, "SEEDS": SEEDS_VERDICT,
                         "SURV_TS": SURV_TS_VERDICT},
               "margins": {"ABOVE_CHANCE": ABOVE_CHANCE, "WIND_MARGIN": WIND_MARGIN,
                           "BEAT_MEM_MARGIN": BEAT_MEM_MARGIN, "SURV_FLOOR": SURV_FLOOR,
                           "SURV_SHORT": SURV_SHORT, "PARTIAL_DECAY": PARTIAL_DECAY,
                           "DPRIME_MIN": DPRIME_MIN, "MEM_MATCHED_MARGIN": MEM_MATCHED_MARGIN,
                           "ID_CEILING_MIN": ID_CEILING_MIN},
               "chance": CHANCE, "codebook": book.tolist()}
    if not a0_pass:
        results["ABORT"] = "A0 anti-cheat FAILED — no verdict rows produced."
        with open(os.path.join(_HERE, "winding_address_results.json"), "w") as f:
            json.dump(results, f, indent=2, default=float)
        print("A0 FAILED — verdict ABORTS (anti-cheat is a hard gate).")
        return results

    trs = rc.make_contexts(N_TRAIN_VERDICT, seed=TASK_TRAIN_SEED)
    hos = rc.make_contexts(N_HO_VERDICT, seed=TASK_HO_SEED)
    # §11 dissociation uses rc.make_context's DUAL target (target=content-routing, target_mem=position-
    # addressed memory-control) on the SAME streams — memory held constant by design, only the answer-
    # selection rule differs (rc.eval_substrate_arm native idiom; the referee-mandated matched control).
    attn = float(rc.attention_baseline(hos, target_key="target")["acc"])
    mem = rc.memory_only_control(trs, hos, seed=90001, target_key="target")
    mem_acc = max(mem["acc_esn_ridge"], mem["acc_ewma_ridge_best"])

    # per (phase, seed, task) winding + cont + fixedk arms
    grid = {}
    for name, K in rc.OP_POINTS:
        grid[name] = {}
        for sd in SEEDS_VERDICT:
            W = rc.make_reservoir(sd, K, L)
            row = {}
            for task in ("routing", "memory_ctrl"):
                tk = "target" if task == "routing" else "target_mem"
                wind = eval_addr_arm(hos, W, ns, n_tot, int_idx, L, sites, book, "wind", dsep, target_key=tk)
                cont = eval_addr_arm(hos, W, ns, n_tot, int_idx, L, sites, book, "cont", dsep, target_key=tk)
                fk = fr.eval_fixedk_baseline(trs, hos, W, L, ns,
                                             int_idx, out_idx, n_tot, evecs, fr.FP_BINS_VERDICT, target_key=tk)
                row[task] = {"winding": wind, "cont_imprint": cont, "cont_fixedk": fk}
            id_arm = fr.eval_flash_id_arm(hos, W, L, ns, int_idx, out_idx, n_tot, evecs,
                                          fr.FP_BINS_VERDICT, target_key="target")
            row["id_ceiling"] = id_arm
            grid[name][sd] = row
            print(f"  [{name:11s} seed{sd}] winding={row['routing']['winding']['acc']:.3f} "
                  f"cont={row['routing']['cont_imprint']['acc']:.3f} "
                  f"fixedK={row['routing']['cont_fixedk']['best_structured']:.3f} id={id_arm['acc']:.3f}")
    results["grid"] = grid

    # survival + capacity + separation at criticality (seed 101)
    Wc = rc.make_reservoir(SEEDS_VERDICT[0], rc.K_CRIT, L)
    surv = survival_curve(Wc, L, ns, n_tot, int_idx, sites, book, dsep, SURV_TS_VERDICT,
                          n_probe=80, seed=505)
    sep = pattern_separation(Wc, L, ns, n_tot, int_idx, sites, book, dsep, n_key_probe=12, n_ctx_per=4,
                             seed=707)
    cap = capacity_curve(Wc, L, ns, n_tot, int_idx, sites, book, dsep, Rs=(3, 4, 6, 8), n_ctx=80, seed=808)
    results["survival"] = surv
    results["separation"] = sep
    results["capacity"] = cap

    # aggregate over seeds -> both-way token (routing task, criticality)
    def mean_arm(task, arm, key, phase):
        vals = []
        for sd in SEEDS_VERDICT:
            a = grid[phase][sd][task][arm]
            vals.append(a[key] if key in a else a.get("best_structured"))
        return float(np.mean(vals))
    w_crit = mean_arm("routing", "winding", "acc", "critical")
    w_ord = mean_arm("routing", "winding", "acc", "ordered")
    w_dis = mean_arm("routing", "winding", "acc", "disordered")
    cont_floor = max(mean_arm("routing", "cont_imprint", "acc", "critical"),
                     mean_arm("routing", "cont_fixedk", "best_structured", "critical"))
    id_ceiling = float(np.mean([grid["critical"][sd]["id_ceiling"]["acc"] for sd in SEEDS_VERDICT]))
    wm_crit = mean_arm("memory_ctrl", "winding", "acc", "critical")
    wm_off = max(mean_arm("memory_ctrl", "winding", "acc", "ordered"),
                 mean_arm("memory_ctrl", "winding", "acc", "disordered"))
    interaction = (w_crit - max(w_ord, w_dis)) - (wm_crit - wm_off)
    surv_op = surv["fidelity"][int(ns)]
    surv_short = surv["fidelity"][int(SURV_TS_VERDICT[0])]
    surv_long = surv["fidelity"][int(SURV_TS_VERDICT[-1])]
    accd = {}
    for sd in SEEDS_VERDICT:
        for d, v in grid["critical"][sd]["routing"]["winding"]["accd"].items():
            accd.setdefault(int(d), []).append(v)
    ds = sorted(accd)
    range_decay = float(np.mean(accd[ds[0]]) - np.mean(accd[ds[-1]])) if len(ds) >= 2 else 0.0

    adj = adjudicate(w_crit, cont_floor, mem_acc, id_ceiling, surv_op, surv_short, surv_long,
                     sep["dprime_S_over_Nz"], interaction, range_decay)
    results["adjudication"] = {**adj, "winding_ordered": w_ord, "winding_disordered": w_dis,
                               "attention_ceiling": attn, "interaction_ROUTING": interaction,
                               "kill_fracs": surv["kill_fracs"]}
    results["runtime_seconds"] = round(time.time() - t0, 1)

    print("\n" + "=" * 98)
    print(f"WINDING-ADDRESS TOKEN = {adj['TOKEN']}")
    print(f"  winding_crit={w_crit:.3f} vs continuous_floor={cont_floor:.3f} (margin {WIND_MARGIN}) | "
          f"mem={mem_acc:.3f} | id_ceiling={id_ceiling:.3f}")
    print(f"  survival: short={surv_short:.2f} operating(@{ns})={surv_op:.2f} long={surv_long:.2f} "
          f"(floor {SURV_FLOOR}) | kill: annih={surv['kill_fracs']['annihilated']:.2f} "
          f"hop={surv['kill_fracs']['hopped']:.2f} | d'={sep['dprime_S_over_Nz']:.2f} | "
          f"interaction={interaction:+.3f} (margin {MEM_MATCHED_MARGIN})")
    print("=" * 98)
    with open(os.path.join(_HERE, "winding_address_results.json"), "w") as f:
        json.dump(results, f, indent=2, default=float)
    print(f"wrote winding_address_results.json ({results['runtime_seconds']} s)")
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", action="store_true", help="GATED verdict grid (refuses until prereg committed)")
    ap.add_argument("--confirm-verdict", action="store_true")
    ap.add_argument("--carry-sweep", action="store_true",
                    help="pre-verdict SEPARATION diagnostic: fidelity+acc vs carry length, both address "
                         "types; finds the separation window + pins the verdict carry (NOT gated)")
    args = ap.parse_args()
    if args.carry_sweep:
        carry_sweep()
        sys.exit(0)
    if args.run:
        ok, why = prereg_committed()
        if not ok:
            print(f"REFUSED: {PREREG} is not git-committed-clean ({why}).")
            print("The verdict grid is FROZEN in that prereg §5 and cannot run until it is committed.")
            sys.exit(2)
        if not args.confirm_verdict:
            print("REFUSED: pass --confirm-verdict to run the frozen verdict grid.")
            sys.exit(2)
        run_verdict()
        sys.exit(0)
    else:
        res = smoke()
        sys.exit(0 if res.get("smoke_pass") else 1)


if __name__ == "__main__":
    main()
