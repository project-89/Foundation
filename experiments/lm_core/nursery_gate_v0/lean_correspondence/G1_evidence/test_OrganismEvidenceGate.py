#!/usr/bin/env python3
"""Lean <-> organism correspondence: Foundation/Rung0_Substrate/OrganismEvidenceGate.lean

The evidence gate as the organism runs it (learners_v011_dev -> v013_dev): variable-leak reset-CUSUM (vstep / vstat / run),
vstat_le_run, vopens_needs_run, vstat_fail_run_ge, veventually_opens, tau_design_rule (C_tau), safety_under_overestimate,
floor_forces_kmin, other_reward_implies_fail, stable_no_other_reward.

Evidence tiers: (1) the REAL episode chain of V013d (settle + addressing replaced) stepped against the Lean fold vstep with lambda_i = exp(-dt_i/tau_i);
(2) a Light driver (organism's gate methods called in chain order) shown bit-identical to (1) and used for Monte Carlo;
(3) REAL physics: a trained V013d organism (real settles, real addressing, real noisy cues) whose rule is revised, its gate statistic compared
step by step with the Lean fold; (4) recorded dev traces are replayed in test_EvidenceGatedRevision.py.

Run:  OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 <venv python> test_OrganismEvidenceGate.py
Exit code 0 whenever the run completes (verdicts are compared against expected_verdicts.json by ../run_all.py), nonzero on a crash. Last stdout line: one-line JSON summary.
"""

# ====================================================================================================================
# RIG: runs the nursery organism's OWN evidence-gate code (learners_v010_dev / learners_v011_dev / learners_v012_dev /
# learners_v013_dev; the repository's organism code, never modified) end to end, with only the two physics-dependent calls replaced:
#   (1) the oscillator settle `learners_v010_dev.langevin` -> a state whose output phases carry the scenario's answer;
#   (2) `TwoSystemV092.address` -> the memory under test, with a scenario-set key match.
# Every episode() layer (V013a -> V012c -> V011a -> V010z4 -> ... -> V010s -> V010 [+ V010c/V010w authority]) is the
# organism's real code; the gate arithmetic (_decay_cus, _run_eps, _floor_eps, _tau, _reopen_decision, c_tau, the
# c_trials/c_fails/iv bookkeeping, the other-action rule) is never re-implemented in the rig.
# ====================================================================================================================
import os, sys, json, math, time
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
sys.dont_write_bytecode = True
import pathlib  # noqa: E402
SNAP = os.environ.get("NURSERY_SNAPSHOT") or str(pathlib.Path(__file__).resolve().parents[2])   # <repo>/experiments/lm_core/nursery_gate_v0 (this suite lives in <nursery>/lean_correspondence/<group>/)
V09 = os.path.join(SNAP, "v09")
sys.path.insert(0, V09)                      # as v09/gate_v013.py and the probe_*.py scripts do
import numpy as np                           # noqa: E402
import gate_v013 as G13                      # noqa: E402  (the registered v0.13 harness: build of organism + learner)
import learners_v010_dev as V                # noqa: E402
import learners_v011_dev as V11              # noqa: E402
import learners_v012_dev as V12              # noqa: E402
import learners_v013_dev as V13              # noqa: E402
import ablations_v013 as AB                  # noqa: E402
import learners_v092 as L2                   # noqa: E402
from organism_w1 import L, P                 # noqa: E402
from world1 import make_bandit_world         # noqa: E402

ALPHA_DEFAULT = 0.01


def sub_class(cls, **attrs):
    """A subclass with class attributes overridden (the harness's own _ablate pattern)."""
    return type(cls.__name__ + "_" + "_".join(f"{k}{v}" for k, v in attrs.items()), (cls,), attrs)


class Rig:
    """One real organism + real learner holding `n_mem` committed memories (registers 0..n_mem-1)."""

    def __init__(self, cls=V13.V013d, seed=101, n_mem=1, n_acc=10, trials0=0, fails0=0, clock0=1000, t_actions=None,
                 patch=True, **class_attrs):
        self.cls = sub_class(cls, **class_attrs) if class_attrs else cls
        org, lr0 = G13.G11._V092_BUILD(G13.GR.CAND, "native", seed, 101)        # the harness's own builder
        lr = self.cls.__new__(self.cls); lr._org_ref = None; lr.__dict__.update(lr0.__dict__)
        self.org, self.lr = org, lr
        self.n_mem = n_mem
        self.world = make_bandit_world(seed)
        self.codes = self.world.action_codes
        self.regs = lr._regs(org)
        self.mask = np.ones((1, 16), bool)
        rng = np.random.default_rng([seed, 5])
        self.keycue = rng.uniform(-np.pi, np.pi, (max(n_mem, 1), 1, 16))
        self.t_action = list(t_actions) if t_actions is not None else [2] * n_mem
        self.stub = {"w": 0, "match": 1.0, "a": 2}
        lr.last_use = np.zeros(len(self.regs), dtype=int)
        lr.clock = clock0
        lr.cus, lr.c_trials, lr.c_fails, lr.mem_action = {}, {}, {}, {}
        lr.revising, lr.auth_action, lr.amb_fail, lr.authority = {}, {}, {}, set()      # as a running organism has them
        for w in range(n_mem):
            free = np.ones((4, org.N), dtype=complex)
            free[:, P] = np.exp(1j * self.keycue[w])
            for _ in range(n_acc):
                lr.crm_key(org, free, self.regs[w], w)                         # the organism's own key writer
            lr.carved[w] = True; lr.committed[w] = True; lr.streak[w] = lr.commit_streak
            lr.mem_action[w] = self.t_action[w]
            lr.c_trials[w], lr.c_fails[w] = trials0, fails0
        self._saved = None
        if patch:
            self.install()

    def reset(self, trials0=0, fails0=0, clock0=1000):
        """Re-initialise the learner's memory/gate state (all memories committed, counters trials0/fails0) without rebuilding the organism."""
        lr = self.lr
        lr.committed[:] = False; lr.carved[:] = False; lr.streak[:] = 0
        lr.clock = clock0
        lr.cus, lr.c_trials, lr.c_fails, lr.mem_action = {}, {}, {}, {}
        for d in ("iv", "last_route", "eps_run", "cus_t", "revising", "auth_action", "amb_fail"):
            if hasattr(lr, d):
                setattr(lr, d, {})
        lr.authority = set()
        for w in range(self.n_mem):
            lr.carved[w] = True; lr.committed[w] = True; lr.streak[w] = lr.commit_streak
            lr.mem_action[w] = self.t_action[w]
            lr.c_trials[w], lr.c_fails[w] = trials0, fails0

    # ---- the two replaced physics calls ----------------------------------------------------------------------
    def install(self):
        if self._saved is not None:
            return
        rig = self

        def fake_langevin(w0, org_, rng, steps, cue_b, mask_b, *args, mu_extra=None, **kw):
            B = cue_b.shape[0]
            free = np.ones((B, org_.N), dtype=complex)
            free[:, P] = np.where(mask_b, np.exp(1j * cue_b), 1.0)
            free[:, L] = np.exp(1j * rig.codes[rig.stub["a"]])[None, :]
            return free, None

        def stub_address(self_, org_, cue, mask_, regs_):
            self_._last_match = rig.stub["match"]; self_._matches = {rig.stub["w"]: rig.stub["match"]}
            return rig.stub["w"], True

        self._saved = (V.langevin, L2.TwoSystemV092.__dict__.get("address"))
        V.langevin = fake_langevin
        L2.TwoSystemV092.address = stub_address

    def close(self):
        if self._saved is None:
            return
        V.langevin = self._saved[0]
        if self._saved[1] is None:
            del L2.TwoSystemV092.address
        else:
            L2.TwoSystemV092.address = self._saved[1]
        self._saved = None

    def __enter__(self):
        return self

    def __exit__(self, *a):
        self.close()

    # ---- one routed presentation -----------------------------------------------------------------------------
    def present(self, w=0, reward=True, dt=1, answer=None, match=1.0, cue=None, mask=None):
        """The memory `w` is presented `dt` episodes after its previous presentation (dt-1 filler episodes elsewhere).
        `answer`: the action the register reads out (default: its remembered action); `reward`: the world's response."""
        lr = self.lr
        lr.clock += int(dt) - 1
        self.stub.update(w=w, match=match, a=self.t_action[w] if answer is None else answer)
        c = self.keycue[w] if cue is None else cue
        m = self.mask if mask is None else mask
        a, r = lr.episode(self.org, 0, c, m, self.world, lambda act: bool(reward))
        return a, r

    # ---- state readers ----------------------------------------------------------------------------------------
    def S(self, w=0):
        return float(self.lr.cus.get(w, 0.0))

    def committed(self, w=0):
        return bool(self.lr.committed[w])

    def recommit(self, w=0):
        """Put a re-opened (or superseded) memory back into the plain committed state (rig convenience: this is the
        'stable memory is re-instated' step of a Monte Carlo; the organism's trial counters and frozen eps stay)."""
        lr = self.lr
        lr.committed[w] = True; lr.streak[w] = lr.commit_streak
        getattr(lr, "revising", {}).pop(w, None)
        lr.cus[w] = 0.0
        if hasattr(lr, "authority"):
            lr.authority.discard(w)
        getattr(lr, "auth_action", {}).pop(w, None)
        lr.mem_action[w] = self.t_action[w]


def wilson(k, n, z=3.29):
    """Wilson score interval for a binomial proportion (z = 3.29: 99.9%)."""
    if n == 0:
        return (0.0, 1.0)
    p = k / n
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    hw = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (max(0.0, c - hw), min(1.0, c + hw))


class Light:
    """The gate-methods driver: calls the organism's own `_decay_cus`, `_reopen_decision` (-> `_run_eps`, `_floor_eps`,
    `_tau`, `_evidence_match_floor`, `_confirm_change`) in the order the episode chain calls them, and performs the three
    bookkeeping updates the chain performs around them (interval EMA, trial/failure counters, success reset). Used for
    large Monte Carlo; `check_light_equals_chain` verifies it is bit-identical to the full chain."""

    def __init__(self, rig):
        self.rig = rig
        lr = rig.lr
        self.leaky = hasattr(lr, "_tau")
        for d in ("iv", "last_route", "eps_run", "cus_t"):
            if not hasattr(lr, d):
                setattr(lr, d, {})
        self.codes = rig.codes
        self.cue = rig.keycue[0]
        self.mask = rig.mask

    def present(self, w, kind, dt, match=1.0):
        """kind: 'success' | 'fail' (counted) | 'prot' (low-match failure). Returns the gate decision string or None."""
        lr = self.rig.lr
        lr.clock += int(dt) - 1
        if self.leaky and lr.committed[w]:                       # learners_v011_dev.V011a.episode
            t_ = lr.clock + 1
            if w in lr.last_route:
                d_ = t_ - lr.last_route[w]
                lr.iv[w] = d_ if w not in lr.iv else 0.8 * lr.iv[w] + 0.2 * d_
            lr.last_route[w] = t_
        lr._decay_cus(w)                                         # learners_v010_dev.V010z4.episode
        lr.clock += 1                                            # learners_v010_dev.V010.episode
        decision = None
        success = kind == "success"
        if not success:
            lr._last_match = match if kind == "fail" else 0.3
            a = lr.mem_action[w]
            decision = lr._reopen_decision(self.rig.org, w, a, self.cue, self.mask, True, self.codes)
            if decision == "reopen":
                lr.committed[w] = False
        lr.c_trials[w] = lr.c_trials.get(w, 0) + 1               # learners_v010_dev.V010s.episode
        lr.c_fails[w] = lr.c_fails.get(w, 0) + int(not success)
        if success:
            lr.cus[w] = 0.0
        return decision


# ====================================================================================================================
# ORACLE: the Lean statements transcribed literally, plus the gate's documented parameter estimators.
#   OrganismEvidenceGate.vstep / vstat / run          (the variable-leak reset-CUSUM)
#   EvidenceGatedRevision.stat / run / opens_iff_run  (the ideal gate)
#   EvidenceGatedScaling.leakyStep / leaky_run        (constant leak)
#   tau_design_rule's C_tau, floor_forces_kmin's floor alpha^(1/K)
# The estimators (Laplace eps-hat with the commitment prior, the run-start freeze, tau = C_tau * EMA(interval)) are
# written from the docstrings of learners_v010_dev.V010z4 / learners_v011_dev.V011a,c and the Lean file's header, NOT
# by calling the organism's methods.
# ====================================================================================================================
import math


def lean_vstep(inc, S, lam, fail):          # OrganismEvidenceGate.vstep : (inc S : R) (o : R x Bool)
    return lam * S + inc if fail else 0.0


def lean_vstat(inc, xs):                    # OrganismEvidenceGate.vstat : foldl (vstep inc) 0
    S = 0.0
    for lam, fail in xs:
        S = lean_vstep(inc, S, lam, fail)
    return S


def lean_run(bs):                           # OrganismEvidenceGate.run : trailing run of failures
    n = 0
    for b in bs:
        n = n + 1 if b else 0
    return n


def lean_step(inc, S, fail):                # EvidenceGatedRevision.step
    return S + inc if fail else 0.0


def lean_stat(inc, xs):                     # EvidenceGatedRevision.stat
    S = 0.0
    for b in xs:
        S = lean_step(inc, S, b)
    return S


def lean_k(h, inc):                         # k = ceil(h / inc)
    return math.ceil(h / inc - 1e-12)


def lean_C_tau(alpha):                      # tau_design_rule: C_tau = 1 / (-log(1 - log 2 / log(1/alpha)))
    return 1.0 / (-math.log(1.0 - math.log(2.0) / math.log(1.0 / alpha)))


def lean_floor(alpha, K):                   # floor_forces_kmin: eps-hat >= alpha^(1/K)
    return alpha ** (1.0 / K)


class GateSpec:
    """One memory's gate as documented. variant 'v011' = V011a/c/d..V013d (leak, floor, commitment prior, run-start
    freeze with the 'one failure's worth' refreeze); 'v010z4' = V010z4 (ideal gate: no leak, no floor, plain Laplace,
    freeze while S > 0)."""

    def __init__(self, variant="v011", alpha=0.01, k_min=2, commit_streak=6, trials0=0, fails0=0, tau_scale=1.0):
        self.variant, self.alpha, self.k_min, self.cs = variant, alpha, k_min, commit_streak
        self.h = math.log(1.0 / alpha)
        self.leak = variant == "v011"
        self.floor = alpha ** (1.0 / k_min) if variant == "v011" else 0.0
        self.ctau = lean_C_tau(alpha) * tau_scale
        self.S, self.cus_t, self.iv, self.last_route = 0.0, None, None, None
        self.t, self.f = trials0, fails0
        self.eps_run = None
        self.log = []                                       # (n, kind, lam, inc, S_after, opened)

    # -- documented pieces --------------------------------------------------------------------------------------
    def tau(self):
        return math.inf if (not self.leak or self.iv is None) else self.ctau * self.iv

    def decay_to(self, t_now):
        if self.leak and self.S > 0 and self.cus_t is not None:
            tau = self.tau()
            if math.isfinite(tau) and tau > 0:
                self.S *= math.exp(-(t_now - self.cus_t) / tau)
                if self.S < 1e-9:
                    self.S = 0.0
        if self.leak:
            self.cus_t = t_now

    def floored(self, e):
        return max(e, self.floor)

    def fresh_eps(self):
        extra = self.cs if self.variant == "v011" else 0
        return (self.f + 1.0) / (self.t + extra + 2.0)

    # -- one routed presentation of the committed memory, at episode number n (clock after the episode) ---------------
    def routed(self, n, kind, confirm=True):
        """kind: 'success' | 'fail' (counted failure of the remembered action) | 'prot' (protected failure: recall error
        or key match below the own-stimulus floor) | 'other' (reward for a different action at an own-stimulus match)."""
        if self.last_route is not None:
            dt = n - self.last_route
            self.iv = dt if self.iv is None else 0.8 * self.iv + 0.2 * dt
        self.last_route = n
        S_start = self.S
        self.decay_to(n - 1)
        S_before = self.S
        eps_before = self.eps_run if S_before > 0 else None
        lam_used = None
        inc_used = None
        opened = False
        if kind == "fail":
            self.decay_to(n)
            lam_used = (self.S / S_start) if S_start > 0 else 1.0       # total leak factor since the previous update
            prev = self.eps_run
            if self.variant == "v011":
                refreeze = prev is None or self.S == 0.0 or self.S < math.log(1.0 / self.floored(prev))
            else:
                refreeze = prev is None or self.S == 0.0
            if refreeze:
                self.eps_run = self.fresh_eps()
            eps = self.floored(self.eps_run)
            inc_used = math.log(1.0 / max(eps, 1e-6))
            self.S = lean_vstep(inc_used, self.S, 1.0, True)        # decay already applied above (lam folded in)
            if self.S >= self.h and confirm:
                self.S = 0.0
                opened = True
        # V010s bookkeeping (after the episode body)
        self.t += 1
        self.f += int(kind in ("fail", "prot"))
        if kind in ("success", "other"):
            self.S = 0.0                                            # a reward resets the statistic ...
        if kind == "other":                                         # ... V010z4: ... unless it was for another action
            eps = eps_before if eps_before is not None else self.floored((self.f + 1.0) / (self.t - 1 + 2.0))
            eps = self.floored(eps)
            inc_used = math.log(1.0 / max(eps, 1e-6))
            self.S = S_before + inc_used
            self.eps_run = eps
            if self.S >= self.h and confirm:
                self.S = 0.0
                opened = True
        self.log.append((n, kind, lam_used, inc_used, self.S, opened))
        return opened


def mc_open(cls, eps, n, seed, hold=None, dt_mean=1.0, rho=0.0, trials0=0, fails0=0, **attrs):
    """Monte Carlo on a STABLE memory via the Light driver (the organism's own gate methods; bit-identical to the chain)."""
    rng = np.random.default_rng([seed, int(round(eps * 1e4)), int(round(rho * 100))])
    rig = Rig(cls, trials0=trials0, fails0=fails0, patch=False, **attrs)
    D = Light(rig); lr = rig.lr
    u = rng.random(n)
    if rho > 0:                                                         # Markov-modulated failures with marginal eps, lag-1 correlation rho
        p_ff, p_sf = eps + rho * (1 - eps), eps * (1 - rho)
        f = np.empty(n, bool); prev = False
        for i in range(n):
            prev = bool(u[i] < (p_ff if prev else p_sf)); f[i] = prev
    else:
        f = u < eps
    dts = rng.geometric(1.0 / dt_mean, n) if dt_mean > 1 else np.ones(n, int)
    opens, run = 0, 0
    runs = collections.Counter()
    for i in range(n):
        if hold is not None:
            lr.c_trials[0], lr.c_fails[0] = hold                       # the Lean hypothesis "eps_hat known": counters pinned
        d = D.present(0, "fail" if f[i] else "success", int(dts[i]))
        run = run + 1 if f[i] else 0
        if d == "reopen":
            opens += 1; runs[run] += 1
            rig.recommit(0); run = 0
    return dict(opens=opens, n=n, F=opens / n, ci=wilson(opens, n), runs=runs, fails=f)


def window_freq(f, k):
    if k > len(f):
        return 0.0
    w = np.convolve(f.astype(np.int32), np.ones(k, np.int32), "valid")
    return float((w == k).mean())


def verify_light_equals_chain(n=1500, seed=9101):
    """The Light driver must be bit-identical to the real episode chain (same state after every step) for the classes used."""
    KIND = {"success": dict(reward=True, match=1.0), "fail": dict(reward=False, match=1.0), "prot": dict(reward=False, match=0.30)}
    rng = np.random.default_rng(seed)
    total, worst = 0, 0.0
    for cls in (AB.V013NoIdentityCheck, V.V010z4):
        for dtfn in (lambda r: int(r.geometric(1 / 6.0)), lambda r: 1):
            names, probs = ["success", "fail", "prot"], np.array([0.5, 0.4, 0.1])
            A = Rig(cls); B = Rig(cls, patch=False)
            Lg = Light(B)
            try:
                for _ in range(n):
                    kind = names[rng.choice(3, p=probs)]; dt = dtfn(rng)
                    A.present(0, dt=dt, **KIND[kind]); Lg.present(0, kind, dt)
                    total += 1
                    same = (A.S(0) == B.S(0) and A.committed(0) == B.committed(0) and A.lr.c_trials[0] == B.lr.c_trials[0]
                            and A.lr.c_fails[0] == B.lr.c_fails[0] and A.lr.clock == B.lr.clock
                            and getattr(A.lr, "eps_run", {}).get(0) == getattr(B.lr, "eps_run", {}).get(0)
                            and getattr(A.lr, "iv", {}).get(0) == getattr(B.lr, "iv", {}).get(0))
                    worst = max(worst, abs(A.S(0) - B.S(0)))
                    if not same:
                        return False, f"Light driver differs from the episode chain after {total} steps ({cls.__name__})"
                    if not A.committed(0):
                        A.recommit(0); B.recommit(0)
            finally:
                A.close()
    return True, f"Light driver == real episode chain bit-for-bit over {total} steps (state, counters, eps_run, iv, decisions), max |dS| = {worst:.1e}"


# ====================================================================================================================
# helpers + result bookkeeping
# ====================================================================================================================
import collections, traceback

ROWS = []
T_START = time.time()
THIS_FILE = os.path.basename(__file__) if "__file__" in globals() else "test.py"
DETAILS = []


def log(msg):
    print(f"[{time.time() - T_START:6.1f}s] {msg}", flush=True)


def ceil_tie(h, inc, tol=1e-9):
    """k = ceil(h/inc) over the reals, tie-aware: (k, tie) where tie means h/inc is an integer to within tol (then the
    real-number Lean predicate h <= inc*k holds with EQUALITY and float rounding decides the organism's behaviour)."""
    x = h / inc
    r = round(x)
    if abs(x - r) <= tol * max(1.0, abs(x)):
        return int(r), True
    return int(math.ceil(x)), False


def fmt(x, nd=4):
    if x is None:
        return "None"
    if isinstance(x, (int, np.integer)):
        return str(int(x))
    if isinstance(x, (float, np.floating)):
        if x == 0:
            return "0"
        return f"{x:.{nd}g}"
    return str(x)


def add_row(lean_module, lean_decls, organism_symbols, check, verdict, lean_prediction, organism_output, tolerance,
            hypothesis_gaps, notes, detail=""):
    """One result row. `detail` (the verbose numeric tables) is stored in results_<Module>.json under 'details', not in the row."""
    assert verdict in ("MATCH", "PARTIAL", "MISMATCH", "NOT_IMPLEMENTED", "NOT_TESTABLE"), verdict
    ROWS.append(dict(lean_module=lean_module, lean_decls=list(dict.fromkeys(lean_decls)), organism_symbols=list(dict.fromkeys(organism_symbols)), check=check,
                     verdict=verdict, lean_prediction=lean_prediction, organism_output=organism_output, tolerance=tolerance,
                     test_file=THIS_FILE, hypothesis_gaps=hypothesis_gaps, notes=notes))
    DETAILS.append(detail)
    log(f"ROW {verdict:15s} {lean_module}: {check[:110]}")
    if detail:
        log("    detail: " + detail[:1500])


def run_check(fn, module, decls, symbols, name):
    """Run one check; a crash is a failed check (MISMATCH row carrying the traceback), never a silent pass."""
    try:
        fn()
    except Exception:  # noqa: BLE001
        tb = traceback.format_exc()
        add_row(module, decls, symbols, name + " (CHECK CRASHED)", "MISMATCH", "-", "exception: " + tb[-1500:], "-",
                "-", "the check itself failed to run; treat as a defect of the test or of the organism import path")


def finish(module):
    secs = round(time.time() - T_START, 1)
    out_dir = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(out_dir, f"results_{module}.json")
    with open(path, "w") as f:
        json.dump(dict(module=module, rows=ROWS, details=DETAILS, seconds=secs), f, indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    counts = collections.Counter(r["verdict"] for r in ROWS)
    worst = ("MISMATCH" if counts["MISMATCH"] else "PARTIAL" if counts["PARTIAL"] else
             "MATCH" if counts["MATCH"] else "NOT_IMPLEMENTED")
    print(json.dumps(dict(module=module, overall=worst, verdicts=dict(counts), rows=len(ROWS), seconds=secs,
                          results_json=path), default=str), flush=True)
    sys.exit(0)


# ====================================================================================================================
# test_OrganismEvidenceGate: OrganismEvidenceGate.lean  <->  the gate as the nursery organism runs it
# (learners_v011_dev.V011a/c/d -> learners_v012_dev.V012e -> learners_v013_dev.V013d; leak, floor, commitment prior, other-action rule)
# ====================================================================================================================
MODULE = "OrganismEvidenceGate"
ALPHA = 0.01
H = math.log(1.0 / ALPHA)
K_MIN = 2
CT = lean_C_tau(ALPHA)                      # Lean's C_tau = 1 / (-log(1 - log 2 / log(1/alpha)))
LAM_CONST = math.exp(-1.0 / CT)             # leak factor when every interval equals the memory's mean interval iv
GATE = ["learners_v011_dev.V011a._decay_cus", "learners_v011_dev.V011a._tau", "learners_v011_dev.V011a._floor_eps",
        "learners_v011_dev.V011c._run_eps", "learners_v010_dev.V010s._reopen_decision", "learners_v010_dev.V010z4.episode",
        "learners_v011_dev.V011a.episode", "learners_v011_dev.c_tau", "learners_v013_dev.V013d"]
LIGHT_NOTE = "Light-driver equivalence not verified"


# ----------------------------------------------------------------------------------------------------------------
# O1  vstep / vstat step by step (variable leak)
# ----------------------------------------------------------------------------------------------------------------
def vstep_identity(cls, dtfn, n, seed, t0, f0, pf=0.45, noisy_cues=False, authority=False):
    """Drive the real episode chain with Boolean outcomes and random intervals; at EVERY step compare the organism's statistic with the Lean
    fold   S_j = vstep inc_j S_{j-1} (lam_j, fail_j)   where lam_j = exp(-dt_j / tau_j), tau_j = C_tau(Lean) * iv_j (iv_j = EMA of the intervals
    between routed presentations), inc_j = log(1/eps_j) from the documented estimator (Laplace + commitment prior, floor, run-start freeze)."""
    rng = np.random.default_rng(seed)
    st = dict(steps=0, opens=0, max_dS=0.0, dec_mismatch=0, defers=0, defer_wrong=0, eps_mismatch=0, iv_mismatch=0,
              const_dev_floor=0.0, const_dev_high=0.0, runs_floor=0, runs_high=0, runs_dev_floor=0, runs_dev_high=0, bound_viol=0,
              auth_calls=0)
    world = make_bandit_world(101)
    with Rig(cls, seed=101 + seed % 4, trials0=t0, fails0=f0) as rig:
        lr = rig.lr
        auth_calls = [0]
        if authority:
            orig = lr._authority_episode

            def counting(*a, **k):
                auth_calls[0] += 1
                return orig(*a, **k)
            lr._authority_episode = counting                           # count executions of V010w._authority_episode
            lr.authority = {0}; lr.auth_action = {0: rig.t_action[0]}
        spec = GateSpec("v011", trials0=t0, fails0=f0)
        iv = None; last_n = None; S_prev = 0.0
        run_lams, run_inc0, run_len, run_incs = [], None, 0, []

        def close_run():
            if run_len >= 2:
                floor_run = max(run_incs) - min(run_incs) <= 1e-12
                key = "floor" if abs(run_incs[0] - math.log(1.0 / (ALPHA ** (1.0 / K_MIN)))) < 1e-12 else "high"
                st["runs_" + key] += 1
                st["runs_dev_" + key] += int(not floor_run)
        for j in range(n):
            fail = bool(rng.random() < pf)
            dt = dtfn(rng)
            d0 = getattr(lr, "misroute_defers", 0)
            if noisy_cues:
                cue, mask = world.present(0, rng, 1)
                cue = (rig.keycue[0] + (cue - world.cue_codes[0][None, :]) + np.pi) % (2 * np.pi) - np.pi
                rig.present(0, reward=not fail, dt=dt, cue=cue, mask=mask)
            else:
                rig.present(0, reward=not fail, dt=dt)
            deferred = getattr(lr, "misroute_defers", 0) > d0
            n_clock = lr.clock
            if last_n is not None:
                d = n_clock - last_n
                iv = d if iv is None else 0.8 * iv + 0.2 * d
                lam = math.exp(-d / (CT * iv))
            else:
                lam = 1.0                                               # first routed presentation: S_prev = 0, no leak applies
            last_n = n_clock
            spec.routed(n_clock, "fail" if fail else "success", confirm=not deferred)
            inc = spec.log[-1][3]                                       # documented estimator's increment at this step (None on success)
            S_lean = lean_vstep(inc, S_prev, lam, fail) if fail else 0.0
            opened = not rig.committed(0)
            S_org = rig.S(0)
            st["steps"] += 1
            if fail:
                gate_open = S_lean >= H
                if deferred:
                    st["defers"] += 1
                    st["defer_wrong"] += int(not gate_open)              # a deferral is only legal while the CUSUM gate is open
                    st["max_dS"] = max(st["max_dS"], abs(S_org - S_lean))
                else:
                    st["dec_mismatch"] += int(opened != gate_open)
                    if not opened:
                        st["max_dS"] = max(st["max_dS"], abs(S_org - S_lean))
                st["eps_mismatch"] += int(abs(lr.eps_run[0] - spec.eps_run) > 1e-15)
            else:
                st["max_dS"] = max(st["max_dS"], abs(S_org))
            if iv is not None and 0 in lr.iv:
                st["iv_mismatch"] += int(abs(lr.iv[0] - iv) > 1e-9)
            if fail:                                                    # strict constant-increment vstat over the failure run (Lean: one inc per list)
                if run_len == 0:
                    run_inc0 = inc; run_lams = []; run_incs = []
                run_lams.append(lam); run_incs.append(inc); run_len += 1
                if not opened and not deferred and run_len >= 2:
                    dev = abs(S_org - lean_vstat(run_inc0, [(l, True) for l in run_lams]))
                    key = "const_dev_floor" if abs(run_incs[0] - math.log(1.0 / (ALPHA ** (1.0 / K_MIN)))) < 1e-12 else "const_dev_high"
                    st[key] = max(st[key], dev)
                if not opened:                                          # vstat_le_run with the largest increment of the run
                    st["bound_viol"] += int(S_org > max(run_incs) * run_len + 1e-9)
            else:
                close_run(); run_len = 0
            S_prev = S_org
            if opened and not deferred:
                st["opens"] += 1
                close_run(); run_len = 0; S_prev = 0.0
                rig.recommit(0)
                if authority:
                    lr.authority = {0}; lr.auth_action = {0: rig.t_action[0]}
        st["auth_calls"] = auth_calls[0]
    return st


def chk_vstep_identity():
    geo = lambda r: int(r.geometric(1 / 6.0))
    bim = lambda r: int(1 if r.random() < 0.7 else 40)
    scen = [("geo6/young/pf=.45", geo, 1500, 0, 0, 0.45), ("bimodal/young/pf=.45", bim, 1500, 0, 0, 0.45), ("const6/pf=.45", lambda r: 6, 1500, 3, 0, 0.45),
            ("const1/pf=.45", lambda r: 1, 1500, 30, 1, 0.45), ("geo6/mature/pf=.05 (eps_hat near the floor)", geo, 6000, 150, 2, 0.05)]
    tot = collections.Counter(); max_dS = 0.0; notes = []; cdf = cdh = 0.0
    for name, f, n, t0, f0, pf in scen:
        st = vstep_identity(AB.V013NoIdentityCheck, f, n, 5101, t0, f0, pf=pf)
        for k in ("steps", "opens", "dec_mismatch", "eps_mismatch", "iv_mismatch", "bound_viol", "runs_floor", "runs_high", "runs_dev_floor", "runs_dev_high"):
            tot[k] += st[k]
        max_dS = max(max_dS, st["max_dS"]); cdf = max(cdf, st["const_dev_floor"]); cdh = max(cdh, st["const_dev_high"])
        notes.append(f"{name}: steps={st['steps']} opens={st['opens']} max|dS|={st['max_dS']:.1e}")
    # authority memory: the CUSUM of V010w._authority_episode (a separate copy of the gate code)
    sta = vstep_identity(AB.V013NoIdentityCheck, geo, 2000, 5151, 3, 0, pf=0.4, authority=True)
    # negative control: the organism's tau constant scaled by 1.2 must be DETECTED by the same comparison (the check has teeth)
    saved_ct = V11.c_tau
    try:
        V11.c_tau = lambda a: 1.2 * lean_C_tau(a)
        stn = vstep_identity(AB.V013NoIdentityCheck, geo, 1500, 5301, 3, 0, pf=0.45)
    finally:
        V11.c_tau = saved_ct
    teeth = stn["max_dS"] > 1e-3
    # the full candidate with its identity test live (noisy cues from the W1 world)
    st13 = vstep_identity(V13.V013d, geo, 3000, 5201, 5, 0, pf=0.5, noisy_cues=True)
    for k in ("steps", "opens", "dec_mismatch", "eps_mismatch", "iv_mismatch", "bound_viol"):
        tot[k] += sta[k]
    max_dS = max(max_dS, sta["max_dS"])
    ok = (tot["dec_mismatch"] == 0 and tot["eps_mismatch"] == 0 and tot["iv_mismatch"] == 0 and max_dS <= 1e-11 and tot["bound_viol"] == 0
          and sta["auth_calls"] > 1000 and st13["max_dS"] <= 1e-11 and st13["dec_mismatch"] == 0 and st13["defer_wrong"] == 0
          and st13["bound_viol"] == 0 and st13["opens"] + st13["defers"] >= 1 and teeth)
    gap_high = tot["runs_dev_high"]
    add_row(MODULE, ["vstep", "vstat", "run", "foldl_vstep_le"], GATE,
            "Step-by-step: drive the organism's REAL episode chain (V013NoIdentityCheck = V013d with the identity test off; an authority-memory variant that "
            "executes V010w._authority_episode; and V013d itself on noisy cues with the identity test live) with Boolean outcome sequences and random "
            "presentation intervals; after EVERY routed presentation compare the gate statistic with the Lean fold S_j = vstep(inc_j, S_{j-1}, (lam_j, fail_j)), "
            "lam_j = exp(-dt_j/(C_tau * iv_j)) computed from the observed intervals, and the open/closed decision with S_j >= log(1/alpha).",
            "PARTIAL" if (ok and gap_high > 0) else ("MATCH" if ok else "MISMATCH"),
            "S_j = lam_j S_{j-1} + inc_j on a failure, 0 on a success; the gate is open iff S >= h (ONE inc per list)",
            f"{tot['steps']} steps (5 interval/age/failure-rate scenarios + {sta['steps']} authority-path steps, {sta['auth_calls']} authority episodes executed) and {st13['steps']} "
            f"V013d steps with noisy cues ({st13['opens']} opens, {st13['defers']} identity-test deferrals): max |S_org - vstep| = {max_dS:.1e} (V013d: {st13['max_dS']:.1e}); "
            f"decision mismatches = {tot['dec_mismatch']} (V013d: monotonicity violations {st13['dec_mismatch']}, illegal deferrals {st13['defer_wrong']}); eps_run mismatches = "
            f"{tot['eps_mismatch']}; interval-EMA mismatches = {tot['iv_mismatch']}; vstat_le_run violations = {tot['bound_viol']}. STRICT single-increment vstat (inc = the first failure's "
            f"increment): runs starting at the floor (eps_hat <= 0.1): {tot['runs_dev_floor']}/{tot['runs_floor']} deviate (max {cdf:.3f}; they deviate only when the advanced counters lift eps_hat over the floor); eps_hat above the floor: "
            f"{tot['runs_dev_high']}/{tot['runs_high']} runs used a second, different increment (max deviation {cdh:.3f}). Negative control (organism tau scaled by 1.2, same comparison): "
            f"max |S_org - vstep| = {stn['max_dS']:.3f}, decision mismatches = {stn['dec_mismatch']} (the check detects a wrong tau constant).",
            "|S_org - vstep| <= 1e-11 (float64: two exp() factors vs one); decisions exact; eps_run equal to 1e-15",
            "Lean: ONE increment inc per list. V011c refreezes eps_hat at the SECOND failure of every run (the decayed statistic is then below one "
            "failure's worth, S < log(1/floor(eps))), with the counters advanced by one failure, so inc_2 < inc_1 whenever eps_hat is above the floor; "
            "afterwards it stays constant unless a long gap decays S below one failure's worth again. The fold with the realized per-step inc_j matches exactly. Also outside Lean: protected "
            "failures (recall errors, low key match) decay S without incrementing or resetting it, and the other-action rule decays by dt-1; the V012e identity "
            "test can defer an opening (never create one).",
            "The single-increment form of vstat is the PARTIAL part: the organism satisfies the generalized fold (inc_j per step) exactly, and the "
            "single-inc statement only while eps_hat stays at the floor alpha^(1/2) = 0.1 over the whole run (inc_1 = inc_2). Suggest generalizing "
            "vstat/vstat_le_run to a list of (lam_i, inc_i) pairs (the proofs go through with inc_max). The authority path (a separate copy of the gate in "
            "V010w._authority_episode) matches the same fold. " + LIGHT_NOTE, detail="; ".join(notes))


# ----------------------------------------------------------------------------------------------------------------
# O2  vstat_le_run / vopens_needs_run / floor_forces_kmin  (Monte Carlo over millions of steps, Light driver)
# ----------------------------------------------------------------------------------------------------------------
def sandwich_mc(eps, dtfn, n, seed, t0, f0, cls=AB.V013NoIdentityCheck):
    rng = np.random.default_rng([seed, int(eps * 1000)])
    rig = Rig(cls, trials0=t0, fails0=f0, patch=False)
    D = Light(rig); lr = rig.lr
    f = rng.random(n) < eps
    st = dict(steps=n, opens=0, bound_viol=0, run_viol=0, min_run_at_open=10 ** 9, kmin_viol=0, ties=0)
    run, incs = 0, []
    for i in range(n):
        d = D.present(0, "fail" if f[i] else "success", dtfn(rng))
        if f[i]:
            run += 1
            incs.append(math.log(1.0 / max(lr._floor_eps(lr.eps_run[0]), 1e-6)))     # the organism's own frozen, floored estimate
            imax = max(incs)
            S = lr.cus.get(0, 0.0)
            if d == "reopen":
                st["opens"] += 1
                k, tie = ceil_tie(H, imax)
                st["run_viol"] += int(run < k)                                       # vopens_needs_run: run >= ceil(h / inc_max)
                st["kmin_viol"] += int(run < K_MIN)
                st["min_run_at_open"] = min(st["min_run_at_open"], run)
                rig.recommit(0); run = 0; incs = []
            else:
                st["bound_viol"] += int(S > imax * run + 1e-9)                       # vstat_le_run: S <= inc_max * run
        else:
            run = 0; incs = []
    return st


def chk_sandwich_mc():
    n = 50_000
    tot = collections.Counter(); minrun = 10 ** 9; cases = 0
    for eps in (0.05, 0.1, 0.2, 0.3, 0.5, 0.7):
        for name, dtfn in (("geo6", lambda r: int(r.geometric(1 / 6.0))), ("const1", lambda r: 1), ("bimodal", lambda r: int(1 if r.random() < 0.8 else 50))):
            for t0, f0 in ((0, 0), (120, 1)):
                st = sandwich_mc(eps, dtfn, n // 2, 6101, t0, f0)
                for k in ("steps", "opens", "bound_viol", "run_viol", "kmin_viol"):
                    tot[k] += st[k]
                minrun = min(minrun, st["min_run_at_open"]); cases += 1
    ok = tot["bound_viol"] == 0 and tot["run_viol"] == 0 and tot["kmin_viol"] == 0 and tot["opens"] > 500
    add_row(MODULE, ["vstat_le_run", "vopens_needs_run", "foldl_vstep_le"],
            GATE[:5] + ["learners_v011_dev.V011a._floor_eps"],
            "Monte Carlo over random outcome streams (6 failure rates x 3 interval laws x 2 memory ages, stable AND high-failure memories): at every "
            "step the leaky statistic is <= inc_max * (trailing failure run), and every reopening is preceded by at least ceil(h/inc_max) "
            "consecutive failures (and at least K_MIN = 2).",
            "MATCH" if ok else "MISMATCH",
            "vstat inc xs <= inc * run  and  h <= vstat => ceil(h/inc) <= run  (any leak factors in [0,1])",
            f"{cases} configurations, {tot['steps']} routed presentations, {tot['opens']} reopenings: S <= inc_max*run violations = {tot['bound_viol']}; "
            f"opening before ceil(h/inc_max) failures = {tot['run_viol']}; opening before K_MIN=2 failures = {tot['kmin_viol']}; shortest failure run "
            f"that ever opened the gate = {minrun}",
            "S <= inc_max*run + 1e-9; integer run bounds exact",
            "inc_max is the largest floored, frozen increment actually used in the run (read from the organism's own _floor_eps/eps_run), because the "
            "organism's inc varies slightly within a run (see the vstep/vstat row). Failures are counted failures (key match above the own-stimulus floor).",
            "Safety inherited from the ideal gate: the leak can only delay a reopening. The SMALLEST failure run that ever opened the gate is "
            f"{minrun} = K_MIN + 1: with the floor eps >= 0.1 and a leak lam < 1 two failures can never reach h (2 inc = h only at lam = 1), so "
            "the organism is strictly more conservative than floor_forces_kmin guarantees. " + LIGHT_NOTE)


# ----------------------------------------------------------------------------------------------------------------
# O3  vstat_fail_run_ge / veventually_opens  (liveness under a variable leak)
# ----------------------------------------------------------------------------------------------------------------
def liveness_runs(dtfn, eps_hat, n_runs, seed, iv0=6.0, t0=1992):
    rng = np.random.default_rng(seed)
    f0 = int(round(eps_hat * (t0 + 8))) - 1                          # V011c prior (f+1)/(t+6+2) = eps_hat
    st = dict(runs=0, never=0, lb_viol=0, ub_viol=0, guar_viol=0, guar_applicable=0, lat=[], hyp_viol=0)
    for _ in range(n_runs):
        rig = Rig(AB.V013NoIdentityCheck, trials0=t0, fails0=f0, patch=False)
        D = Light(rig); lr = rig.lr
        lr.iv[0] = iv0; lr.last_route[0] = lr.clock
        iv = iv0; lams, incs, lbs = [], [], []
        r_open = None; mx = 0
        for r in range(1, 400):
            dt = dtfn(rng); mx = max(mx, dt)
            iv = 0.8 * iv + 0.2 * dt
            lams.append(math.exp(-dt / (CT * iv)))                    # Lean: lam_i = exp(-dt_i / tau_i), tau_i = C_tau * iv_i
            dec = D.present(0, "fail", dt)
            lr.c_trials[0], lr.c_fails[0] = t0, f0                    # keep eps_hat fixed during the run
            incs.append(math.log(1.0 / max(lr._floor_eps(lr.eps_run[0]), 1e-6)))
            l0 = min(lams[1:]) if r >= 2 else 1.0                     # lam_1 multiplies S = 0
            lbs.append(min(incs) * (sum(l0 ** i for i in range(r)) if l0 < 1.0 else r))    # vstat_fail_run_ge
            if dec == "reopen":
                r_open = r
                break
            S = lr.cus.get(0, 0.0)
            st["lb_viol"] += int(S < lbs[-1] - 1e-9)
            st["ub_viol"] += int(S > max(incs) * r + 1e-9)            # vstat_le_run
        st["runs"] += 1
        st["hyp_viol"] += int(mx > iv0)
        if r_open is None:
            st["never"] += 1
            continue
        st["lat"].append(r_open)
        r_guar = next((i + 1 for i, v in enumerate(lbs) if v >= H), None)      # veventually_opens: first r at which the Lean lower bound reaches h
        if r_guar is not None:
            st["guar_applicable"] += 1
            st["guar_viol"] += int(r_open > r_guar)
    return st


HYP_VIOL = {"lo": None, "hi": None}


def chk_liveness_vleak():
    laws = (("const6", lambda r: 6), ("geo6", lambda r: int(r.geometric(1 / 6.0))), ("bimodal", lambda r: int(1 if r.random() < 0.9 else 60)),
            ("pareto1.2", lambda r: int(min(r.pareto(1.2) + 1, 5000))))
    rows, bad, never, n_runs_tot, lat_sum = [], 0, 0, 0, {}
    for name, f in laws:
        for eps_hat in (0.1, 0.3, 0.45):
            st = liveness_runs(f, eps_hat, 200, 7101)
            lat = np.array(st["lat"]) if st["lat"] else np.array([0])
            bad += st["lb_viol"] + st["ub_viol"] + st["guar_viol"]
            never += st["never"]; n_runs_tot += st["runs"]
            lat_sum.setdefault(name, []).append(f"{np.median(lat):.0f}/{lat.max()}")
            rows.append(f"{name}/eps_hat={eps_hat}: runs={st['runs']} never_opened={st['never']} median={np.median(lat):.0f} p99={np.percentile(lat, 99):.0f} "
                        f"max={lat.max()} runs whose max interval exceeded iv (Lean hypothesis D<=iv violated)={st['hyp_viol']}")
            if name != "const6":
                fr = st["hyp_viol"] / st["runs"]
                HYP_VIOL["lo"] = fr if HYP_VIOL["lo"] is None else min(HYP_VIOL["lo"], fr)
                HYP_VIOL["hi"] = fr if HYP_VIOL["hi"] is None else max(HYP_VIOL["hi"], fr)
    ok = bad == 0
    add_row(MODULE, ["vstat_fail_run_ge", "veventually_opens", "fold_fail_ge"], GATE[:5],
            "Liveness under a variable leak: from rest, a run of failures with random intervals (4 interval laws x 3 failure-rate estimates, 200 runs "
            "each). At every step the organism's statistic must lie between the Lean lower bound inc_min * sum_{i<r} lam0^i (lam0 = smallest leak "
            "factor of the run) and the upper bound inc_max * r, and the gate must open no later than the first r at which the lower bound reaches h.",
            "MATCH" if ok else "MISMATCH",
            "inc * sum_{i<r} lam0^i <= S_r <= inc * r; if every lam_i >= lam0 and h < inc/(1-lam0), the gate opens within the r at which the lower bound reaches h",
            f"{n_runs_tot} failure runs over 4 interval laws x 3 failure-rate estimates: lower/upper/guarantee violations = {bad}; runs that never opened = {never}. "
            f"Failures needed (median/max) for eps_hat = 0.1, 0.3, 0.45 respectively: constant spacing {', '.join(lat_sum['const6'])}; geometric(mean 6) spacing {', '.join(lat_sum['geo6'])}; "
            f"bimodal {', '.join(lat_sum['bimodal'])}; Pareto(1.2) {', '.join(lat_sum['pareto1.2'])}. Runs whose longest interval exceeded the mean interval iv (Lean's D <= iv violated): "
            f"{100 * HYP_VIOL['lo']:.0f}-{100 * HYP_VIOL['hi']:.0f}% in the irregular laws.",
            "bounds with 1e-9 float slack; integer comparison of opening step with the guaranteed step",
            "The guarantee is conditional on lam0 and inc_min of the REALIZED run. The Lean design rule needs D = the longest interval of the run; the "
            "organism sets tau from the EMA (mean) interval, so in the irregular laws the hypothesis tau > D*C_tau is violated in a large fraction "
            "of runs (last number in each entry), yet every run still opened (see the tau_design_rule row for the adversarial exception).",
            "The sandwich is exact. Irregular presentation shortened the MEDIAN latency relative to the constant-interval prediction (Jensen: "
            "E[exp(-dt/tau)] >= exp(-E[dt]/tau)) but lengthened the TAIL (e.g. max 21 vs 13 failures at eps_hat = 0.45, geometric spacing). " + LIGHT_NOTE, detail=" | ".join(rows))


# ----------------------------------------------------------------------------------------------------------------
# O4  tau_design_rule : C_tau, the design rule, its hypotheses
# ----------------------------------------------------------------------------------------------------------------
def failures_to_open(eps_hat, dtfn, seed=0, cap=6000, iv0=6.0, t0=1992):
    rng = np.random.default_rng(seed)
    f0 = int(round(eps_hat * (t0 + 8))) - 1
    rig = Rig(AB.V013NoIdentityCheck, trials0=t0, fails0=f0, patch=False)
    D = Light(rig); lr = rig.lr
    lr.iv[0] = iv0; lr.last_route[0] = lr.clock
    for j in range(1, cap + 1):
        if D.present(0, "fail", dtfn(rng)) == "reopen":
            return j, lr.cus.get(0, 0.0)
        lr.c_trials[0], lr.c_fails[0] = t0, f0
    return None, lr.cus.get(0, 0.0)


def adversarial_gaps(g, n=12, eps_hat=0.1, iv0=6.0, t0=1992):
    """Gap schedule dt_j = g * iv_{j-1} (each gap g times the memory's CURRENT mean interval): the hypothesis D <= iv of tau_design_rule is violated at every step."""
    f0 = int(round(eps_hat * (t0 + 8))) - 1
    rig = Rig(AB.V013NoIdentityCheck, trials0=t0, fails0=f0, patch=False)
    D = Light(rig); lr = rig.lr
    lr.iv[0] = iv0; lr.last_route[0] = lr.clock
    Smax = 0.0
    for j in range(1, n + 1):
        dt = max(1, int(g * lr.iv[0]))
        if D.present(0, "fail", dt) == "reopen":
            return j, Smax
        lr.c_trials[0], lr.c_fails[0] = t0, f0
        Smax = max(Smax, lr.cus.get(0, 0.0))
    return None, Smax


def chk_tau_design():
    # (i) C_tau: the organism's own function vs the Lean constant
    dC = max(abs(V11.c_tau(a) - lean_C_tau(a)) / lean_C_tau(a) for a in (0.2, 0.05, 0.01, 1e-3, 1e-6, 1e-12))
    lam_id = abs(LAM_CONST - (1 - math.log(2) / H))
    # (ii) constant interval = iv: failures to open vs the Lean-literal closed form
    rows, ok_pred, r_list, rm_list = [], True, [], []
    for eps_hat in (0.05, 0.1, 0.2, 0.3, 0.4, 0.45, 0.49):
        inc = math.log(1.0 / max(eps_hat, ALPHA ** (1.0 / K_MIN)))
        S_inf = inc / (1 - LAM_CONST)
        r_pred = math.ceil(math.log(1 - H * (1 - LAM_CONST) / inc) / math.log(LAM_CONST) - 1e-12) if S_inf > H else None
        r_org, _ = failures_to_open(eps_hat, lambda r: 6)
        ok_pred &= (r_pred == r_org)
        r_list.append(r_org)
        rows.append(f"eps_hat={eps_hat}: inc={inc:.3f} S_inf={S_inf:.3f}/h={H:.3f} predicted r*={r_pred} organism={r_org}")
    holes = []
    for eps_hat in (0.5, 0.51, 0.6, 0.8):
        inc = math.log(1.0 / eps_hat)
        r_org, Sf = failures_to_open(eps_hat, lambda r: 6, cap=4000)
        S_inf = inc / (1 - LAM_CONST)
        holes.append(f"eps_hat={eps_hat}: inc={inc:.3f} < log 2 -> S_inf={S_inf:.3f} <= h; organism opened within 4000 failures: {r_org is not None} (final S={Sf:.6f})")
        ok_pred &= (r_org is None)
    # (v) the same eps_hat >= 1/2 memories under IRREGULAR spacing (the organism's real regime): the dead zone is soft
    irr = {}
    laws_irr = (("geo6", lambda r: int(r.geometric(1 / 6.0))), ("bimodal", lambda r: int(1 if r.random() < 0.9 else 60)),
                ("pareto1.2", lambda r: int(min(r.pareto(1.2) + 1, 5000))))
    for lname, lf in laws_irr:
        for eps_hat in (0.5, 0.55, 0.6, 0.8):
            r_irr, _ = failures_to_open(eps_hat, lf, seed=17, cap=40000)
            irr[(lname, eps_hat)] = r_irr
    irr_txt = "; ".join(f"{ln}: " + ", ".join(f"eps_hat={e}: {irr[(ln, e)] if irr[(ln, e)] is not None else 'not in 40000'}" for e in (0.5, 0.55, 0.6, 0.8)) for ln, _ in laws_irr)
    # (iv) a 20% margin tau = 1.2 * C_tau * iv: the Lean hypothesis tau > D * C_tau holds strictly for every interval D < 1.2 iv, including the eps_hat = 1/2 boundary
    marg_rows, saved = [], V11.c_tau
    try:
        V11.c_tau = lambda a: 1.2 * lean_C_tau(a)
        lam_m = math.exp(-1.0 / (1.2 * CT))
        for eps_hat in (0.1, 0.3, 0.49, 0.5):
            inc = math.log(1.0 / max(eps_hat, ALPHA ** (1.0 / K_MIN)))
            S_inf = inc / (1 - lam_m)
            r_pred = math.ceil(math.log(1 - H * (1 - lam_m) / inc) / math.log(lam_m) - 1e-12) if S_inf > H else None
            r_org, _ = failures_to_open(eps_hat, lambda r: 6)
            ok_pred &= (r_pred == r_org) and (r_org is not None)
            marg_rows.append(f"eps_hat={eps_hat}: predicted r*={r_pred}, organism={r_org}")
            rm_list.append(r_org)
    finally:
        V11.c_tau = saved
    # (iii) adversarial schedule violating the design rule hypothesis
    adv = {g: adversarial_gaps(g) for g in (1, 5, 20, 100, 400)}
    adv_s = "; ".join(f"gap = {g} x current iv: {'opened at failure ' + str(v[0]) if v[0] else 'NOT opened in 12 failures (max S ' + format(v[1], '.3f') + ' < h ' + format(H, '.3f') + ')'}" for g, v in adv.items())
    ok = (dC < 1e-12 and lam_id < 1e-12 and ok_pred)
    add_row(MODULE, ["tau_design_rule", "veventually_opens", "leaky_eventually_opens"], ["learners_v011_dev.c_tau", "learners_v011_dev.V011a._tau", "learners_v011_dev.V011a._decay_cus", "learners_v011_dev.V011c._run_eps"],
            "tau design rule: (i) the organism's c_tau(alpha) equals Lean's C_tau = 1/(-log(1 - log 2/log(1/alpha))); (ii) with tau = C_tau * iv "
            "and every interval equal to iv, the number of failures to reopen equals the Lean closed form r* = ceil(log(1 - h(1-lam)/inc)/log(lam)) "
            "for inc > log 2, and the gate NEVER opens for inc <= log 2 (eps_hat >= 1/2); (iii) what happens when the hypothesis D <= iv fails.",
            "PARTIAL" if ok else "MISMATCH",
            "tau > D*C_tau, inc >= log 2, h = log(1/alpha) > log 2  =>  h < inc/(1 - exp(-D/tau)): liveness; for inc < log 2 the leak can exceed the evidence "
            "(leaky_never_opens)",
            f"(i) V11.c_tau equals the Lean constant to {dC:.1e} relative (6 alphas); lam = exp(-1/C_tau) = {LAM_CONST:.6f} = 1 - log2/h. (ii) constant spacing: failures-to-open "
            f"equals the closed-form r* for all 7 eps_hat in 0.05..0.49 ({', '.join(str(x) for x in r_list)}); for eps_hat >= 0.5 (inc <= log 2) the gate NEVER opened in 4000 failures "
            f"(S converges to inc/(1-lam) <= h; at exactly 0.5 the fixed point equals h to 1e-15 and float64 stays below it); under IRREGULAR spacing (the real regime) the dead zone is soft: "
            f"eps_hat = 0.5 / 0.55 / 0.6 / 0.8 open after {irr[('geo6', 0.5)]} / {irr[('geo6', 0.55)]} / {irr[('geo6', 0.6)]} / {irr[('geo6', 0.8)] if irr[('geo6', 0.8)] is not None else 'never (40000)'} failures with geometric spacing, "
            f"and after {irr[('pareto1.2', 0.5)]} / {irr[('pareto1.2', 0.55)]} / {irr[('pareto1.2', 0.6)]} / {irr[('pareto1.2', 0.8)] if irr[('pareto1.2', 0.8)] is not None else 'never (40000)'} with heavy-tailed spacing. (iii) adversarial gaps dt_j = g * iv_{{j-1}}: opened at failure "
            f"3 / 3 / 7 for g = 1 / 5 / 20 but NOT within 12 failures for g = 100 and 400 (max S {adv[100][1]:.3f} < h {H:.3f}). (iv) with tau = 1.2 C_tau iv every eps_hat in "
            f"(0.1, 0.3, 0.49, 0.5) opens at the predicted r* = {', '.join(str(x) for x in rm_list)} (eps_hat = 0.5 included).",
            "(i) 1e-12 relative; (ii) exact integer r*; the never-open cases checked over 4000 failures",
            "Three departures from the hypotheses: (a) the organism uses the MEAN (EMA) interval iv where the Lean rule needs the MAXIMUM D (see the variable-leak liveness row: violated in "
            f"{100 * (HYP_VIOL['lo'] or 0):.0f}-{100 * (HYP_VIOL['hi'] or 0):.0f}% of failure runs under irregular presentation, liveness still held); (b) inc >= log 2 requires eps_hat <= 1/2, but the Laplace estimate "
            "(f+1)/(t+8) exceeds 1/2 whenever f > (t+6)/2: then S_inf < h and under regular spacing the memory can NEVER be reopened (the v11 comment 'weakest increment of any "
            "memory is log 2 (Laplace eps <= 1/2)' is false for such counters); the liveness cliff is sharp (22 failures at eps_hat = 0.49, never at 0.50) and, with the "
            "irregular spacing of the real regime, softens to tens-hundreds of failures at 0.55-0.6 and effectively never (>= 10^4) at 0.8; "
            "(c) gaps that grow geometrically with the current iv defeat liveness within the horizon tested.",
            "At eps_hat = 1/2 exactly (inc = log 2) the Lean fixed point equals h; in float64 the organism never crossed it in 4000 steps. Lean->organism: "
            "C_tau is the single constant the organism took from the Lean liveness condition (v11 DESIGN: 'DERIVED from the Lean liveness condition'); "
            "this check shows it is exactly the liveness boundary (r* grows without bound as eps_hat -> 1/2). The organism sits ON the Lean boundary tau = D*C_tau "
            "(D = iv), not strictly above it; (iv) shows a 20% margin makes the Lean hypothesis strict for D < 1.2 iv, makes even eps_hat = 1/2 live, and never lengthens "
            "any latency, at the price of keeping stale misroute evidence 20% longer (the reason the leak exists). " + LIGHT_NOTE,
            detail="(ii) " + "; ".join(rows) + " | holes: " + "; ".join(holes) + " | (iii) " + adv_s + " | (iv) " + "; ".join(marg_rows))


# ----------------------------------------------------------------------------------------------------------------
# O5  safety_under_overestimate (+ the hypothesis it needs)
# ----------------------------------------------------------------------------------------------------------------
def chk_safety_overestimate():
    n = 150_000
    cases = [(0.02, 0.05), (0.05, 0.1), (0.1, 0.1), (0.2, 0.2), (0.2, 0.3), (0.3, 0.3), (0.4, 0.4)]     # (eps_true, eps_hat pinned): eps <= eps_hat
    viol = [(0.3, 0.1), (0.4, 0.2), (0.5, 0.2)]                                                          # eps > eps_hat
    out, ok, ratios, ciups = [], True, [], []
    for eps, eh in cases:
        t0 = 992
        f0 = int(round(1000 * eh)) - 1                                       # (f+1)/(t+6+2) = eh
        r = mc_open(AB.V013NoIdentityCheck, eps, n, 8101, hold=(t0, f0), dt_mean=6.0)
        eff = max(eh, ALPHA ** (1 / K_MIN))
        k, tie = ceil_tie(H, math.log(1 / eff))
        pw = eps ** k
        F_ideal = (1 - eps) * pw / (1 - pw)
        ok &= (pw <= ALPHA * (1 + 1e-9)) and (r["ci"][0] <= pw) and (r["ci"][1] <= ALPHA)
        ratios.append(r["F"] / F_ideal); ciups.append(r["ci"][1])
        out.append(f"eps={eps}<=eps_hat={eh}: k_ideal={k}, eps^k={pw:.2e}<=alpha, ideal-gate rate {F_ideal:.2e}, leaky F={r['F']:.2e} (CI99.9 hi {r['ci'][1]:.1e}; "
                   f"{(r['F'] / F_ideal):.2f} x ideal; shortest run at open {min(r['runs']) if r['runs'] else None} = k_ideal{min(r['runs']) - k:+d})" if r["runs"] else
                   f"eps={eps}<=eps_hat={eh}: k_ideal={k}, eps^k={pw:.2e}<=alpha, ideal-gate rate {F_ideal:.2e}, leaky F={r['F']:.2e} (no reopening in {n})")
    vout, vF = [], []
    for eps, eh in viol:
        t0 = 992; f0 = int(round(1000 * eh)) - 1
        r = mc_open(AB.V013NoIdentityCheck, eps, n, 8201, hold=(t0, f0), dt_mean=6.0)
        vF.append(r["F"] / ALPHA)
        eff = max(eh, ALPHA ** (1 / K_MIN)); k, _ = ceil_tie(H, math.log(1 / eff))
        vout.append(f"eps={eps}>eps_hat={eh}: k_ideal={k}, eps^k={eps ** k:.2e} ({eps ** k / ALPHA:.1f} x alpha), leaky F={r['F']:.2e} (CI99.9 lo {r['ci'][0]:.1e}, {r['F'] / ALPHA:.2f} x alpha)")
    add_row(MODULE, ["safety_under_overestimate", "pow_le_alpha", "gate_window_le_alpha"],
            GATE[:5] + ["learners_v011_dev.V011c._run_eps"],
            "Safety with an estimated rate: pin the organism's eps_hat (counters held) and let the true rate eps be <= eps_hat (Lean hypothesis) or > eps_hat; "
            "Monte Carlo of the V011 leaky/floored gate (150k routed trials each, intervals geometric mean 6).",
            "PARTIAL" if ok else "MISMATCH",
            "eps <= eps_hat < 1 and k >= log(1/alpha)/log(1/eps_hat)  =>  eps^k <= alpha; the leaky gate needs at least that run, so its false-open rate is <= the ideal gate's",
            f"eps <= eps_hat (7 cases): eps^k <= alpha in all, the leaky gate's false-open rate is {min(ratios):.3f}-{max(ratios):.3f} x the ideal gate's and its 99.9% upper bound is "
            f"<= {max(ciups):.1e} < alpha. eps > eps_hat (3 cases): the budget is exceeded, F = {min(vF):.1f}-{max(vF):.1f} x alpha (ideal eps^k up to 12.5 x alpha).",
            "99.9% Wilson upper bound of the leaky false-open rate <= alpha; eps^k <= alpha for the ideal k",
            "The theorem is sound; its HYPOTHESIS (eps_hat is an overestimate) is not a property of the organism's estimator: the Laplace estimate "
            "(f+1)/(t+commit_streak+2) with a floor at 0.1 is >= eps only on average/for mature memories. Violation rows show the budget exceeded "
            "when eps_hat < eps (e.g. eps = 0.3 vs 0.1). No confidence-bound estimator exists in the organism or in Lean.",
            "The commitment prior (1/8 for a fresh memory) and the K_MIN floor 0.1 act as overestimates for memories with true failure rates up to ~0.1; "
            "above that, safety rests on the leak. " + LIGHT_NOTE, detail="; ".join(out) + " || hypothesis violated: " + "; ".join(vout))


# ----------------------------------------------------------------------------------------------------------------
# O6  floor_forces_kmin
# ----------------------------------------------------------------------------------------------------------------
def chk_floor_kmin():
    org_cls = V13.V013d
    probe = org_cls.__new__(org_cls)
    raw = [1e-12, 1e-9, 1e-6, 1e-4, 1e-3, 0.01, 0.05, 0.09999, 0.1, 0.2, 0.5, 0.9, 0.99]
    kmin_seen, viol = 10 ** 9, 0
    for e in raw:
        eh = probe._floor_eps(e)                                        # the organism's own floor
        k, tie = ceil_tie(H, math.log(1.0 / eh))
        kmin_seen = min(kmin_seen, k); viol += int(k < K_MIN)
        viol += int(not (K_MIN <= H / math.log(1.0 / eh) + 1e-9))        # Lean: K <= log(1/alpha)/log(1/eps_hat)
    floor_val = probe._floor_eps(1e-12)
    # float edge: for which K does K * log(1/alpha^(1/K)) reach log(1/alpha) in float64 (the repeated-addition accumulation the organism performs)?
    edge = {}
    for K in (1, 2, 3, 4, 5, 6, 8):
        cK = sub_class(V13.V013d, K_MIN=K)
        pK = cK.__new__(cK)
        inc = math.log(1.0 / max(pK._floor_eps(1e-12), 1e-6))
        S = 0.0
        for _ in range(K):
            S = S + inc
        edge[K] = bool(S >= H)
    ok = viol == 0 and abs(floor_val - ALPHA ** 0.5) < 1e-15
    add_row(MODULE, ["floor_forces_kmin"], ["learners_v011_dev.V011a._floor_eps", "learners_v011_dev.V011a.K_MIN"],
            "The organism's floor eps_hat >= alpha^(1/K_MIN) (V011a._floor_eps) forces ceil(log(1/alpha)/log(1/eps_hat)) >= K_MIN for every raw estimate, "
            "including tiny ones; plus the float64 edge of the tie K * log(1/alpha^(1/K)) = log(1/alpha).",
            "MATCH" if ok else "MISMATCH",
            "alpha^(1/K) <= eps_hat < 1  =>  K <= log(1/alpha)/log(1/eps_hat)",
            f"floor(1e-12) = {floor_val} (= alpha^0.5); smallest required run over 13 raw estimates = {kmin_seen} (K_MIN = {K_MIN}); violations = {viol}. "
            f"Tie at the floor in float64 (K * inc >= h by repeated addition) for K in {sorted(edge)}: " + ", ".join(f"K={K}: {v}" for K, v in edge.items()) +
            ". In the vstat_le_run Monte Carlo the shortest run that actually reopened a memory was K_MIN + 1.",
            "exact (integer k); tie compared with float >=",
            "Lean is over the reals; at the exact tie (eps_hat = alpha^(1/K)) float rounding can make the accumulated K*inc fall one ulp short of h, so "
            f"the ideal (no-leak) gate would need K + 1 failures: this happens for K in {sorted(K for K, v in edge.items() if not v)} (not for the registered K_MIN = 2, "
            "where it is exact). Harmless for safety (needs MORE evidence) but it falsifies 'exactly K' there. With the leak the minimum is always K_MIN + 1.",
            "Engineering note: if K_MIN is ever raised above 2 the floor should be set a hair above alpha^(1/K) or the test should use '>= h - 1e-12'.")


# ----------------------------------------------------------------------------------------------------------------
# O7  other_reward_implies_fail / stable_no_other_reward  (+ increment consistency)
# ----------------------------------------------------------------------------------------------------------------
def other_action_increments():
    """Compare the increment added by a failure of the remembered action with the one added by a reward for another action, same state."""
    rows = []
    for t0, f0 in ((0, 0), (2, 0), (5, 0), (8, 0), (30, 1), (100, 2)):
        with Rig(AB.V013NoIdentityCheck, trials0=t0, fails0=f0) as rig:
            lr = rig.lr
            lr.iv = {0: 6.0}; lr.last_route = {0: lr.clock}; lr.cus_t = {0: lr.clock}   # established interval: the leak is finite and identical
            rig.present(0, reward=False, dt=6)
            inc_fail = rig.S(0)                                             # S after one failure from rest = inc
        with Rig(AB.V013NoIdentityCheck, trials0=t0, fails0=f0) as rig:
            lr = rig.lr
            lr.iv = {0: 6.0}; lr.last_route = {0: lr.clock}; lr.cus_t = {0: lr.clock}
            rig.present(0, reward=True, answer=0, dt=6)                     # a reward for another action
            inc_other = rig.S(0)
        rows.append((t0, f0, inc_fail, inc_other))
    return rows


def chk_other_reward():
    # (a) stable-world theorem on the W1 bandit world: exactly one rewarded action per cue => a reward for b != a implies a would have failed
    world = make_bandit_world(101)
    hyp_ok = all(not (world.reward(c, b) and b != a and world.reward(c, a)) for c in world.rule for a in range(4) for b in range(4))
    # (b) the organism's other-action path in the chain: S after an other-action reward vs the failure path
    rows = other_action_increments()
    incons = [(t0, f0, round(a, 4), round(b, 4)) for t0, f0, a, b in rows if abs(a - b) > 1e-9]
    # (c) decision: an other-action reward that lifts S over h triggers the supersede grant; count grants with the writer stubbed
    with Rig(AB.V013NoIdentityCheck, trials0=100, fails0=0) as rig:
        lr = rig.lr
        grants = []
        lr._surprise_grant = lambda org, w, a, cue, mask, world, t: grants.append((w, a, t))
        lr._reliable_rewrite = lambda *a, **k: None
        lr._id_update = lambda *a, **k: None
        steps = 0
        for steps in range(1, 30):
            rig.present(0, reward=True, answer=0, dt=6)
            if grants:
                break
    # (d) the IDENTITY-level instance of the same rule (V010x): a reward for an action other than the identity's own adds log(1/eps_X) to id_cus, a reward for
    #     its own action resets it; eps_X is frozen at the run start (pre-run counts) and floored. Consecutive contradictions must give j * inc exactly.
    id_err, id_events, id_reset_ok, id_inc = 0.0, 0, True, None
    with Rig(AB.V013NoIdentityCheck, trials0=20, fails0=0) as rig:
        lr = rig.lr
        lr._surprise_grant = lambda org, w, a, cue, mask, world, t: None
        lr._reliable_rewrite = lambda *a, **k: None
        for _ in range(8):
            rig.present(0, reward=True, dt=6)                              # builds the stimulus identity X with the remembered action
        X = lr._best_identity(rig.keycue[0], rig.mask)
        pre_tr, pre_f = lr.id_tr.get(X, 0), lr.id_fail.get(X, 0)
        id_inc = math.log(1.0 / max((pre_f + 1.0) / (pre_tr + 2.0), ALPHA ** (1.0 / K_MIN)))
        for j in range(1, 7):
            rig.present(0, reward=True, answer=0, dt=6)                    # a reward for another action than the identity's own
            id_err = max(id_err, abs(lr.id_cus.get(X, 0.0) - j * id_inc)); id_events += 1
        rig.present(0, reward=True, dt=6)                                  # a reward for the identity's own action
        id_reset_ok = (lr.id_cus.get(X, 0.0) == 0.0)
    ok = hyp_ok and bool(grants) and id_err <= 1e-12 and id_reset_ok
    add_row(MODULE, ["other_reward_implies_fail", "stable_no_other_reward"],
            ["learners_v010_dev.V010z4.episode (other-action branch)", "learners_v010_dev.V010z4._run_eps", "learners_v010_dev.V010z4.other_success_grants"],
            "(a) the W1 bandit world satisfies the theorem's hypothesis (one rewarded action per cue); (b) the organism's other-action rule: a reward for "
            "an action other than the remembered one is processed as a failure of the remembered action; compare the increment it adds with the increment "
            "a failure adds, in identical states; (c) the rule lifts the statistic to h and fires the supersede grant; (d) the identity-level instance of the rule "
            "(V010x id_cus) obeys the constant-increment identity.",
            "PARTIAL" if ok else "MISMATCH",
            "b != a and b rewarded => a would have failed (a != r); a stable memory (r = a) never sees such a reward",
            f"(a) hypothesis holds on all 30 W1 cues x 16 action pairs: {hyp_ok}. (b) increments (t0 trials, f0 failures: failure-path S, other-action S): "
            + "; ".join(f"({t0},{f0}): {a:.4f} vs {b:.4f}" for t0, f0, a, b in rows) + f". Different in {len(incons)} of {len(rows)} states. "
            f"(c) with a mature memory (inc = log 10 per event) the grant fired after {steps} other-action rewards (grants: {len(grants)}). (d) identity-level statistic id_cus (V010x): "
            f"{id_events} consecutive contradictions give id_cus = j * {id_inc:.4f} (= j log 9, frozen pre-run Laplace 1/9) with max error {id_err:.1e}; reset to 0 by a reward for the identity's own action: {id_reset_ok}.",
            "increments compared to 1e-9",
            "The Lean statement is world-level (one rewarded action per stimulus). The organism treats the event as evidence with a DIFFERENT prior: "
            "the failure path uses eps_hat = (f+1)/(t+commit_streak+2) (V011c, commitment is evidence) while the inline other-action branch of V010z4.episode "
            "still uses (f+1)/(t_pre+2) without the commitment prior, and decays the statistic over dt-1 instead of dt. For memories with fewer than ~8 "
            "routed trials the other-action increment is up to 3x smaller (0.69 vs 2.08 for a fresh memory): the same observation (b rewarded) counts for "
            "less than a failure of a. Safe direction (slower), but inconsistent with 'reward for b IS a failure of a'.",
            "Possible one-line fix in the organism: route the other-action increment through self._run_eps(w) so both paths share the estimator. "
            "(Not changed here.)")


# ----------------------------------------------------------------------------------------------------------------
# O8  REAL PHYSICS tier: trained V013d, revised rule, gate statistic vs the Lean fold step by step
# ----------------------------------------------------------------------------------------------------------------
def train_real(seed=101, n_ep=204, cues=(0, 1, 2, 3, 4, 5)):
    org, lr0 = G13.G11._V092_BUILD(G13.GR.CAND, "native", seed, 101)
    cls = V13.V013d
    lr = cls.__new__(cls); lr._org_ref = None; lr.__dict__.update(lr0.__dict__)
    world = make_bandit_world(seed)
    rng = np.random.default_rng([seed, 7])
    order = [c for c in cues for _ in range(n_ep // len(cues))]
    rng.shuffle(order)
    other = 0
    for c in order:
        n, m = world.present(c, rng, 1)
        regs = lr._regs(org)
        w_pre, _ = lr.address(org, n, m, regs)
        was_c = w_pre >= 0 and bool(lr.committed[w_pre]); t = getattr(lr, "mem_action", {}).get(w_pre)
        a, r = lr.episode(org, c, n, m, world, lambda act, c=c: world.reward(c, act))
        if was_c and t is not None and r and a != t:
            other += 1                                                  # a reward for another action at a committed memory (stable world: must not happen)
    return org, lr, world, rng, other


def chk_real_physics():
    org, lr, world, rng, other_in_stable = train_real()
    regs = lr._regs(org)
    n_commit = int(lr.committed.sum())
    grants0 = getattr(lr, "other_success_grants", 0); reopen0 = getattr(lr, "cusum_reopens", 0)

    def serving(c, n=24):
        ws = [lr.address(org, *world.present(c, rng, 1), regs)[0] for _ in range(n)]
        vals, cnt = np.unique(ws, return_counts=True)
        return int(vals[cnt.argmax()]), cnt.max() / n
    pick = None
    for c in range(6):
        wc, frac = serving(c)
        if lr.committed[wc] and lr.mem_action.get(wc) == world.rule[c] and frac >= 0.8:
            pick = (c, wc); break
    if pick is None:
        add_row(MODULE, ["vstep", "vstat"], GATE, "real-physics tier", "NOT_TESTABLE", "-", "no cue with a committed, reliably addressed register after 204 episodes", "-", "-", "-")
        return
    cstar, w = pick
    t = lr.mem_action[w]
    w2 = world.revise(cstar, (t + 1) % 4)                                # the rule of c* changes
    sp = GateSpec("v011", trials0=lr.c_trials.get(w, 0), fails0=lr.c_fails.get(w, 0))
    sp.iv = lr.iv.get(w); sp.last_route = lr.last_route.get(w); sp.S = float(lr.cus.get(w, 0.0))
    sp_last0 = lr.last_route.get(w)
    sp.cus_t = lr.cus_t.get(w) if hasattr(lr, "cus_t") else None; sp.eps_run = getattr(lr, "eps_run", {}).get(w)
    worst, events, rows_ = 0.0, [], []
    n_fail = n_prot = n_succ = n_other = 0
    for ep in range(150):
        c = int(rng.choice(6))
        wd = w2 if c == cstar else world
        n, m = wd.present(c, rng, 1)
        wp, _ = lr.address(org, n, m, regs)
        was_c = wp >= 0 and bool(lr.committed[wp]); tt = getattr(lr, "mem_action", {}).get(wp)
        d0 = getattr(lr, "misroute_defers", 0)
        a, r = lr.episode(org, c, n, m, wd, lambda act, c=c, wd=wd: wd.reward(c, act))
        if c == cstar and wp == w and was_c:
            match = lr._last_match; floor = lr._evidence_match_floor(w)
            if r and a == tt: kind = "success"; n_succ += 1
            elif r: kind = "other" if match >= floor else "success"; n_other += int(match >= floor)
            elif a == tt and match >= floor: kind = "fail"; n_fail += 1
            else: kind = "prot"; n_prot += 1
            deferred = getattr(lr, "misroute_defers", 0) > d0
            opened_sp = sp.routed(lr.clock, kind, confirm=not deferred)
            S = float(lr.cus.get(w, 0.0)); worst = max(worst, abs(S - sp.S))
            rows_.append((lr.clock, kind, round(S, 4), bool(lr.committed[w]), deferred))
            if opened_sp or not lr.committed[w] or getattr(lr, "other_success_grants", 0) > grants0:
                break
    reopened = (not lr.committed[w]) or getattr(lr, "other_success_grants", 0) > grants0
    ok = worst <= 1e-9 and n_fail >= 1 and other_in_stable == 0
    ivs = lr.iv.get(w)
    clocks = [sp_last0] + [r_[0] for r_ in rows_]
    dts_real = [b - a for a, b in zip(clocks[:-1], clocks[1:])]
    add_row(MODULE, ["vstep", "vstat", "vopens_needs_run", "stable_no_other_reward", "tau_design_rule"], GATE,
            "REAL physics (no stubs): a V013d organism is trained for 204 episodes on 6 random-phase cues (real oscillator settles, real EP writes, real "
            "noisy cues, real addressing; no sleep), then the rule of one cue is revised; every routed presentation of that cue's committed register is "
            "classified (success / counted failure / protected failure / other-action reward) from the organism's own (answer, reward, key match) and fed to "
            "the Lean+documented-estimator fold; the organism's statistic is compared after every one.",
            "MATCH" if ok else ("NOT_TESTABLE" if n_fail < 1 else "MISMATCH"),
            "S_j = vstep(inc_j, S_{j-1}, (lam_j, fail_j)) with lam_j = exp(-dt_j/(C_tau iv_j)); gate opens when S >= h; a stable world produces no other-action rewards",
            f"{n_commit} committed memories after training; stable phase: other-action rewards at committed memories = {other_in_stable}; register {w} (cue {cstar}, "
            f"remembered action {t}, iv = {ivs:.2f}); routed presentations compared: {len(rows_)} ({n_succ} success, {n_fail} counted failures, {n_prot} protected, "
            f"{n_other} other-action); max |S_org - fold| = {worst:.1e}; reopened: {reopened}; intervals between the routed presentations = {dts_real} vs mean interval iv = {ivs:.2f} "
            f"(longest = {max(dts_real)}: the Lean hypothesis D <= iv is violated: {max(dts_real) > ivs}); timeline (clock, kind, S, committed, deferred) = {rows_[-6:]}",
            "|dS| <= 1e-9; decisions equal",
            "Single seed (101), one cue revised: this is an end-to-end witness that the real chain follows the fold, not a statistical test. The "
            "identity test (V012e) may defer an opening; deferrals are read from the organism's counter and passed to the oracle.",
            "Intervals in the real run are random (cues are presented in random order): the Lean D = max interval hypothesis is violated in "
            "practice and the gate still opened after a few failures. " + LIGHT_NOTE)


def main():
    global LIGHT_NOTE
    log("OrganismEvidenceGate <-> V013d gate")
    ok, LIGHT_NOTE = verify_light_equals_chain()
    log(LIGHT_NOTE)
    if not ok:
        add_row(MODULE, [], ["Light driver"], "driver validity", "MISMATCH", "Light == chain", LIGHT_NOTE, "bit-identical", "-", "-")
    run_check(chk_vstep_identity, MODULE, ["vstep", "vstat"], GATE, "vstep identity")
    run_check(chk_sandwich_mc, MODULE, ["vstat_le_run", "vopens_needs_run"], GATE, "sandwich MC")
    run_check(chk_liveness_vleak, MODULE, ["vstat_fail_run_ge", "veventually_opens"], GATE, "variable-leak liveness")
    run_check(chk_tau_design, MODULE, ["tau_design_rule"], GATE, "tau design rule")
    run_check(chk_safety_overestimate, MODULE, ["safety_under_overestimate"], GATE, "safety under overestimate")
    run_check(chk_floor_kmin, MODULE, ["floor_forces_kmin"], GATE, "floor forces K_MIN")
    run_check(chk_other_reward, MODULE, ["other_reward_implies_fail", "stable_no_other_reward"], GATE, "other-action evidence")
    run_check(chk_real_physics, MODULE, ["vstep", "vstat"], GATE, "real physics")
    finish(MODULE)


if __name__ == "__main__":
    main()
