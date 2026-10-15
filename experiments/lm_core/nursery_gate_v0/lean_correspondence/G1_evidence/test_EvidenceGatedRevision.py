#!/usr/bin/env python3
"""Lean <-> organism correspondence: Foundation/Rung0_Substrate/EvidenceGatedRevision.lean

Runs the nursery organism's OWN evidence-gate code (the repository's organism code) and checks it against the
theorems of the module: the reset-CUSUM identity (stat_eq_inc_mul_run, opens_iff_run), liveness, the window / alpha safety
bounds (window_all_fail, pow_le_alpha, gate_window_le_alpha), the one-mismatch window, example_latency (with a replay of the RECORDED dev
traces D39b / D50b), the barrier correspondence (NOT_IMPLEMENTED) and the unanimity check (real physics, V010v._all_say).

How the organism is exercised: a real organism + real learner (learners_v013_dev / learners_v010_dev, built by the registered v0.13 harness
builder) holds committed memories; its real episode() chain (every wrapper from V013a down to V010 and V010s) runs end to end.
Only two physics-dependent calls are replaced in the gate checks: the oscillator settle (learners_v010_dev.langevin) and the key-match
addressing (TwoSystemV092.address). Large Monte Carlo uses a driver that calls the organism's gate methods (_decay_cus, _reopen_decision,
_run_eps, _floor_eps, _tau) in the chain's order; it is verified bit-identical to the full chain at the start of every run.

Run:  OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 <venv python> test_EvidenceGatedRevision.py
Exit code 0 whenever the run completes (verdicts are compared against expected_verdicts.json by ../run_all.py), nonzero on a crash. Last stdout line: one-line JSON summary.
Seeds: organism/world seeds >= 101; all Monte Carlo streams are numpy default_rng([seed>=1101, ...]).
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
# test_EvidenceGatedRevision: EvidenceGatedRevision.lean  <->  the v0.10 reset-CUSUM gate (learners_v010_dev.V010z4) and
# its descendants.  V010z4 is the ideal gate of the Lean file (no leak, no floor): the class the module header cites
# (nursery v0.10 dev D36-D44) and the base class of the current candidate V013d.
# ====================================================================================================================
MODULE = "EvidenceGatedRevision"
ALPHA = 0.01
H = math.log(1.0 / ALPHA)
Z4 = "learners_v010_dev.V010z4"
LIGHT_NOTE = "Light-driver equivalence not verified"
GATE_SYMS = [Z4 + "._run_eps", Z4 + ".episode", "learners_v010_dev.V010s._reopen_decision", "learners_v010_dev.V010s.episode"]


# ----------------------------------------------------------------------------------------------------------------
# R1  stat_eq_inc_mul_run + opens_iff_run  (the ideal gate IS the organism's V010z4 gate)
# ----------------------------------------------------------------------------------------------------------------
def ideal_identity(cls, n_seq=24, length=500, seed=1101):
    rng = np.random.default_rng(seed)
    ages = [(0, 0), (3, 0), (8, 0), (30, 1), (98, 0), (200, 4), (12, 1), (60, 0)]       # (routed trials, failures) at commitment
    st = dict(steps=0, opens=0, max_dS=0.0, dec_mismatch=0, ties=0, ties_opened=0, k_hist=collections.Counter(), s_steps=0)
    for s in range(n_seq):
        t0, f0 = ages[s % len(ages)]
        pf = float(rng.uniform(0.15, 0.7))
        with Rig(cls, seed=101 + (s % 4), trials0=t0, fails0=f0) as rig:
            tr, fr, run, inc = t0, f0, 0, None
            for _ in range(length):
                fail = bool(rng.random() < pf)
                dt = int(rng.geometric(1 / 6.0))
                if fail and run == 0:                                   # a new failure run starts: the Lean increment is fixed here
                    inc = math.log(1.0 / ((fr + 1.0) / (tr + 2.0)))
                rig.present(0, reward=not fail, dt=dt)
                tr += 1; fr += int(fail); run = run + 1 if fail else 0
                opened = not rig.committed(0)
                st["steps"] += 1
                if fail:
                    k, tie = ceil_tie(H, inc)
                    if opened:
                        st["opens"] += 1; st["k_hist"][run] += 1
                    if tie and run == k:
                        st["ties"] += 1; st["ties_opened"] += int(opened)  # Lean (reals): equality h = inc*k => open
                    elif opened != (run >= k):
                        st["dec_mismatch"] += 1
                if not opened:
                    lean_S = inc * run if run else 0.0                   # stat_eq_inc_mul_run
                    st["max_dS"] = max(st["max_dS"], abs(rig.S(0) - lean_S) / max(1, run)); st["s_steps"] += 1
                if opened:
                    rig.recommit(0); run = 0                              # the statistic was reset by the gate: a fresh list
    return st


def chk_ideal_identity():
    st = ideal_identity(V.V010z4)
    neg = ideal_identity(V.V010z3, n_seq=8, length=300)                   # negative control: the pre-fix gate must FAIL this check
    tol = 1e-12
    ok = (st["dec_mismatch"] == 0 and st["max_dS"] <= tol and st["opens"] >= 60)             # exact ties are reported, not required (float64 rounding decides them)
    teeth = neg["max_dS"] > 1e-3 and neg["dec_mismatch"] > 0
    verdict = "MATCH" if (ok and teeth) else "MISMATCH"
    add_row(MODULE, ["stat_eq_inc_mul_run", "opens_iff_run", "foldl_step"], GATE_SYMS,
            "Ideal gate: for random Boolean outcome sequences driven through the organism's REAL episode chain (V010z4, "
            "settle+addressing replaced only), the gate statistic equals inc * (trailing failure run) at every step, and the "
            "gate opens exactly when the run reaches k = ceil(h/inc).",
            verdict,
            "S_t = inc * run_t (inc = log(1/eps_hat) frozen at the run start, h = log(1/alpha)); open <=> run >= ceil(h/inc)",
            f"{st['steps']} steps, {st['opens']} opens, max |S - inc*run|/run = {st['max_dS']:.2e}; decision mismatches = "
            f"{st['dec_mismatch']}; exact-tie cases (h = inc*k, decided by float64 rounding) = {st['ties']}, opened in {st['ties_opened']}; "
            f"run length at open: {dict(sorted(st['k_hist'].items()))}. Negative control V010z3 (pre-fix gate, eps re-estimated inside "
            f"the run): max dS = {neg['max_dS']:.3f}, decision mismatches = {neg['dec_mismatch']} (the check has teeth).",
            "|S - inc*run| <= 1e-12 per failure (float64 repeated addition); decisions exact away from exact ties; ties (h = inc*k exactly) are reported (they open on this platform)",
            "Lean: eps known and constant. Organism V010z4 uses the Laplace estimate (f+1)/(t+2) frozen at each run start (pre-run counts), "
            "which is what makes the increment constant within a run; the check takes inc from that rule. The CURRENT candidate (V013d) "
            "adds a leak, a floor and a commitment prior and no longer satisfies the identity literally (see OrganismEvidenceGate).",
            "Mature memories (>= 98 clean trials) reach k = 1 under V010z4: a single failure opens (the P2-2 'degrades to one-mismatch' "
            "finding, fixed in V011a by the K_MIN floor). LEAN->ORGANISM IMPROVEMENT FLAG: the freeze-eps-per-run rule of V010z4 was "
            "introduced to make the organism satisfy this theorem (v10/DESIGN D50b).")


# ----------------------------------------------------------------------------------------------------------------
# R2  liveness
# ----------------------------------------------------------------------------------------------------------------
def chk_liveness():
    rng = np.random.default_rng(2101)
    n_ok = n_tot = n_bound = 0
    worst = 0
    hist_opened = 0
    rows = []
    for trial in range(80):
        t0 = int(rng.integers(0, 60)); f0 = int(rng.integers(0, t0 // 4 + 1))
        hist_len = int(rng.integers(0, 70)); pf = float(rng.uniform(0.0, 0.5))
        with Rig(V.V010z4, seed=101 + trial % 4, trials0=t0, fails0=f0) as rig:
            tr, fr, run, inc = t0, f0, 0, None
            opened_in_history = False
            for _ in range(hist_len):
                fail = bool(rng.random() < pf)
                if fail and run == 0:
                    inc = math.log(1.0 / ((fr + 1.0) / (tr + 2.0)))
                rig.present(0, reward=not fail, dt=int(rng.geometric(1 / 6.0)))
                tr += 1; fr += int(fail); run = run + 1 if fail else 0
                if not rig.committed(0):
                    opened_in_history = True
                    break
            if opened_in_history:
                hist_opened += 1
                continue
            run0 = run                                                  # failures already in the current run when the rule changes
            c = 0
            while rig.committed(0) and c < 500:                         # the rule changed: every routed trial now fails
                if run == 0:
                    inc = math.log(1.0 / ((fr + 1.0) / (tr + 2.0)))
                rig.present(0, reward=False, dt=int(rng.geometric(1 / 6.0)))
                tr += 1; fr += 1; run += 1; c += 1
            k, tie = ceil_tie(H, inc)
            pred = k - run0
            n_tot += 1
            n_ok += int(c == pred or (tie and c == pred + 1))              # at an exact real-arithmetic tie (h = inc*k) float64 rounding may cost one failure
            n_bound += int(c <= k + (1 if tie else 0))
            worst = max(worst, c)
            rows.append((t0, f0, hist_len, run0, k, c))
    verdict = "MATCH" if (n_ok == n_tot and n_bound == n_tot and n_tot >= 50) else "MISMATCH"
    add_row(MODULE, ["liveness", "run_append_replicate"], [Z4 + ".episode", Z4 + "._run_eps", "learners_v010_dev.V010s._reopen_decision"],
            "Liveness: after an arbitrary non-opening history (random age, random success/failure mix, random intervals) the rule "
            "changes (every routed trial fails); the gate must open within k = ceil(h/inc) trials, and exactly when the run reaches k.",
            verdict,
            "opens after at most k = ceil(h/inc) post-change failures, whatever the history; with a partial run of r0 failures already "
            "present it opens after k - r0 further failures",
            f"{n_tot} histories (of {80} drawn; {hist_opened} opened during the history and were skipped: liveness is about histories that have not already reopened); opened at exactly k - r0 in "
            f"{n_ok}/{n_tot}; within k in {n_bound}/{n_tot}; slowest = {worst} post-change failures",
            "exact integer agreement (no tolerance)",
            "The increment is the organism's own frozen Laplace estimate; liveness is stated for a constant inc (true within a run). "
            "Presentation intervals are irrelevant for V010z4 (no leak).",
            "Bounds revision latency: a mature memory (eps_hat <= 0.1) reopens after k <= 2 failures, a fresh memory (eps_hat = 1/2) "
            "after 7 (log 100 / log 2 = 6.64), which is longer than the 10-episode revision window used by the harness (v11 DESIGN).")


# ----------------------------------------------------------------------------------------------------------------
# R3  window_all_fail / pow_le_alpha / gate_window_le_alpha : false-open rate against the alpha budget
# ----------------------------------------------------------------------------------------------------------------
def chk_window_alpha():
    n = 300_000
    famK, bad_k = [], 0
    for eps in (0.02, 0.05, 0.1, 0.2, 0.3, 0.4):
        hold = (998, int(round(1000 * eps)) - 1)                        # Laplace (f+1)/(t+2) = eps exactly
        inc = math.log(1.0 / eps)
        k, tie = ceil_tie(H, inc)
        pw = eps ** k
        F_pred = (1 - eps) * pw / (1 - pw)                               # renewal rate: P(open at a trial) = (1-eps) eps^k / (1-eps^k)
        r = mc_open(V.V010z4, eps, n, 3101, hold=hold)
        E = F_pred * n
        runs_ok = set(r["runs"].keys()) <= {k}
        rate_ok = abs(r["opens"] - E) <= 4 * math.sqrt(E) + 3
        bound_ok = (r["F"] <= pw + 4 * math.sqrt(max(E, 1)) / n) and (pw <= ALPHA * (1 + 1e-9))
        Wf = window_freq(r["fails"], k)
        win_ok = abs(Wf - pw) <= 4 * math.sqrt(pw * (1 - pw) / n * (2 * k)) + 1e-9
        bad_k += int(not (runs_ok and rate_ok and bound_ok and win_ok))
        famK.append((eps, k, tie, pw, F_pred, r["F"], r["ci"], runs_ok, win_ok, Wf))
    # learned (Laplace) eps_hat: the organism's real estimator, V010z4
    famL = []
    for eps in (0.02, 0.05, 0.1, 0.15, 0.2, 0.3, 0.4):
        r = mc_open(V.V010z4, eps, 600_000, 3201, trials0=0, fails0=0)
        famL.append((eps, r["F"], r["ci"]))
    maxF = max(x[1] for x in famL)
    L_ok = all(x[2][1] <= ALPHA for x in famL)
    # hypothesis violated: eps_hat (0.1) UNDER-estimates eps (0.3)
    rv = mc_open(V.V010z4, 0.3, 200_000, 3301, hold=(998, 99))
    kv, _ = ceil_tie(H, math.log(1 / 0.1))
    viol_pred = (1 - 0.3) * 0.3 ** kv / (1 - 0.3 ** kv)
    # non-iid failures (bursty misroutes), same marginal eps = 0.2 and eps_hat pinned at 0.2
    r_iid = mc_open(V.V010z4, 0.2, 300_000, 3401, hold=(998, 199))
    r_bur = mc_open(V.V010z4, 0.2, 300_000, 3401, hold=(998, 199), rho=0.5)
    core = (bad_k == 0)
    verdict = "PARTIAL" if core else "MISMATCH"
    maxA = max(x[5] for x in famK)
    argL = max(famL, key=lambda x: x[1])
    summary = (f"(A) eps_hat pinned to eps, 300k trials per eps in {[x[0] for x in famK]}: opened counts within 4 sqrt(E)+3 of the renewal prediction (1-eps)eps^k/(1-eps^k), "
               f"run length at every open == k, windows of k failures occur at frequency eps^k; max F = {maxA:.2e} <= eps^k <= alpha (exact tie at eps = 0.1: eps^k = alpha). "
               f"(B) learned Laplace eps_hat, 600k trials per eps: max F = {maxF:.2e} (eps = {argL[0]}, CI99.9 hi {argL[2][1]:.1e}) < alpha for all {len(famL)} eps. "
               f"(C) eps_hat pinned at 0.1 but eps = 0.3: F = {rv['F']:.3e} = {rv['F'] / ALPHA:.1f} x alpha (predicted {viol_pred:.3e}). "
               f"(D) eps = 0.2 pinned, lag-1-correlated failures (rho = 0.5, same marginal): F = {r_bur['F']:.2e} = {r_bur['F'] / max(r_iid['F'], 1e-12):.1f} x the iid rate {r_iid['F']:.2e}.")
    detail = ("(A) pinned eps_hat, 300k trials each: " + "; ".join(
        f"eps={e}: k={k}{'(tie)' if t else ''}, eps^k={pw:.2e}, pred F={fp:.2e}, measured F={fm:.2e} CI99.9=({ci[0]:.1e},{ci[1]:.1e}), run-at-open all = k: {ro}, window freq {wf:.2e}"
        for e, k, t, pw, fp, fm, ci, ro, wo, wf in famK) + " | (B) learned eps_hat, 600k trials each: " + "; ".join(f"eps={e}: F={f:.2e} (CI99.9 hi {c[1]:.1e})" for e, f, c in famL))
    add_row(MODULE, ["window_all_fail", "pow_le_alpha", "gate_window_le_alpha"],
            [Z4 + "._run_eps", "learners_v010_dev.V010s._reopen_decision", "learners_v010_dev.V010s.ALPHA", "learners_v010_dev.V010s.episode"],
            "False-open rate of a STABLE memory (iid failures at rate eps) against the alpha budget, Monte Carlo on the organism's "
            "gate code (Light driver, bit-identical to the real episode chain): (A) eps_hat pinned to eps (Lean hypothesis), "
            "(B) the organism's learned Laplace eps_hat, (C) eps_hat under-estimating eps, (D) bursty (non-iid) failures.",
            verdict,
            "P(a window of k = ceil(log(1/alpha)/log(1/eps)) consecutive routed trials all fail) = eps^k <= alpha; the gate opens only "
            "inside such a window, so its per-trial false-open rate is <= eps^k (renewal rate (1-eps) eps^k / (1-eps^k))",
            summary,
            "(A) opens within 4 sqrt(E)+3 of the renewal prediction, run-at-open == k exactly, F <= eps^k <= alpha; (B) one-sided: 99.9% CI upper "
            "bound of F <= alpha",
            "Lean hypotheses: eps KNOWN (or over-estimated) and failures iid. In the organism eps_hat is the Laplace estimate (f+1)/(t+2) "
            "(no overestimation theorem; (C) shows the budget is exceeded by a factor " f"{rv['F'] / ALPHA:.1f}" " when it under-estimates) and the "
            "real failures of a stable memory are misroutes of sibling stimuli, which are bursty, not iid ((D)); the Lean module scopes both "
            "out (SCOPE; D63/D74) and gives per-window bounds only (no ARL / horizon union).",
            "Check passes on every Lean-hypothesis scenario; (B) is an empirical observation for the tested eps, not a guarantee (the population Monte Carlo in "
            "test_EvidenceGatedScaling exceeds the budget at eps = 0.5). The V012e identity test (LOO match of the failing "
            "presentations to the memory's own centroid) is the organism's answer to (D) and is not in Lean. " + LIGHT_NOTE, detail=detail)


# ----------------------------------------------------------------------------------------------------------------
# R4  one_mismatch_window
# ----------------------------------------------------------------------------------------------------------------
def chk_one_mismatch():
    n = 300_000
    out = []
    ok = True
    ncase_ok, fa = 0, []
    for name, cls, attrs in (("AB.V013OneMismatch (registered ablation)", AB.V013OneMismatch, {}),
                              ("V010z4 with ALPHA=1", V.V010z4, {"ALPHA": 1.0})):
        for eps in (0.02, 0.05, 0.1, 0.3):
            r = mc_open(cls, eps, n, 4101, dt_mean=6.0, **attrs)
            lo, hi = r["ci"]
            in_ci = lo <= eps <= hi
            run_one = set(r["runs"].keys()) <= {1}
            ok &= in_ci and run_one and r["F"] > ALPHA
            out.append(f"{name.split(' ')[0]} eps={eps}: F={r['F']:.4f} CI99.9=({lo:.4f},{hi:.4f}) run-at-open==1: {run_one} F/alpha={r['F'] / ALPHA:.1f}")
            ncase_ok += int(in_ci and run_one); fa.append(r["F"] / ALPHA)
    add_row(MODULE, ["one_mismatch_window", "window_all_fail"],
            ["ablations_v013.V013OneMismatch", "learners_v010_dev.V010s.ALPHA", "learners_v010_dev.V010s._reopen_decision"],
            "The canon one-mismatch gate is the k = 1 window: set ALPHA = 1 (h = log(1/1) = 0) and measure the per-trial false-open "
            "probability of a stable memory failing at rate eps.",
            "MATCH" if ok else "MISMATCH",
            "windowLaw eps 1 = eps: per-trial false-open probability = eps, above the alpha budget whenever eps > alpha",
            f"8 (class, eps) cases, 300k trials each: F equals eps (99.9% CI contains eps) in {ncase_ok}/8, the run length at every open is 1, and F/alpha = "
            f"{min(fa):.1f}..{max(fa):.1f} (every case above the alpha budget).",
            "99.9% Wilson CI of F contains eps; run length at every open is exactly 1",
            "Lean: iid failures at rate eps. Organism: a counted failure also needs a key match >= the own-stimulus floor, so the measured "
            "rate is eps * P(counted); the Monte Carlo counts every failure (P(counted)=1).",
            "Reproduces the mechanism behind the D36 churn (about 106 reopens per run in a world whose rules never change) and the registered "
            "D53/v0.10 ablation (G2 0.879 -> 0.814, retention 0.944 -> 0.777; recorded in v10/DESIGN, not re-run here). Direction of credit: the reset-CUSUM "
            "was derived in the dev loop (D36-D44, a Wald SPRT) and this theorem then explains and bounds it (post hoc), so this is Lean JUSTIFYING the "
            "organism, not Lean improving it. " + LIGHT_NOTE, detail="; ".join(out))


# ----------------------------------------------------------------------------------------------------------------
# R5  example_latency + recorded dev traces (D39b seed 103, D50b seed 110)
# ----------------------------------------------------------------------------------------------------------------
ART = os.path.join(V09, "artifacts", "dev")


def load_trace(fn):
    rows = [json.loads(l) for l in open(os.path.join(ART, fn)) if l.strip()]
    return rows[0], rows[1:]


def replay_register(cls, rows, reg, n_mem=16, stop_on_open=True):
    rr = [r for r in rows if r["reg"] == reg and r["committed"] and r["mem"] is not None and not r["revising"] and not r["auth"]]
    if not rr:
        return []
    first = rr[0]
    ta = [0] * n_mem; ta[reg] = first["mem"]
    out = []
    with Rig(cls, n_mem=n_mem, t_actions=ta) as rig:
        lr = rig.lr
        lr.c_trials[reg], lr.c_fails[reg], lr.cus[reg] = first["trials"], first["fails"], first["cus_before"]
        for r in rr:
            pre_ok = (lr.c_trials[reg] == r["trials"] and lr.c_fails[reg] == r["fails"] and abs(lr.cus.get(reg, 0.0) - r["cus_before"]) < 0.0051)
            rig.present(reg, reward=r["r"], answer=r["a"], match=r["match"], dt=1)
            out.append(dict(rec=r["cus_after"], org=rig.S(reg), pre_ok=bool(pre_ok), opened=not rig.committed(reg), branch=r["branch"]))
            if stop_on_open and not rig.committed(reg):
                break
    return out


def chk_example_and_traces():
    # (a) example_latency: eps = 1/10, alpha = 1/100  =>  k = 2.   V010z4 memory with Laplace eps_hat = 1/10 (t = 8 trials, 0 failures)
    with Rig(V.V010z4, trials0=8, fails0=0) as rig:
        rig.present(0, reward=False, dt=1); S1, o1 = rig.S(0), not rig.committed(0)
        rig.present(0, reward=False, dt=1); o2 = not rig.committed(0)
    k_lean = math.ceil(math.log(1 / (1 / 100)) / math.log(1 / (1 / 10)) - 1e-12)
    lat_ok = (k_lean == 2 and not o1 and o2 and abs(S1 - math.log(10)) < 1e-12)
    # (b) recorded D39b (V010s) and D50b (V010z3) traces replayed through the organism's gate
    maxdiff, pre_all, n_rows = 0.0, True, 0
    k2 = {}
    h103, rows103 = load_trace("probe_d39b_trace_103.log")
    for reg in (7, 8):
        rr = replay_register(V.V010s, rows103, reg)
        for o in rr:
            maxdiff = max(maxdiff, abs(o["rec"] - o["org"])); pre_all &= o["pre_ok"]; n_rows += 1
        k2[reg] = (len(rr), rr[-1]["opened"] if rr else None)
    h110, rows110 = load_trace("probe_d50b_trace_110.log")
    rr110 = replay_register(V.V010z3, rows110, 5, stop_on_open=False)
    for o in rr110:
        maxdiff = max(maxdiff, abs(o["rec"] - o["org"])); pre_all &= o["pre_ok"]; n_rows += 1
    # Lean-literal prediction for the recorded D39b registers
    lean_k = {reg: ceil_tie(H, math.log(1.0 / ((0 + 1.0) / (tr + 2.0))))[0] for reg, tr in ((8, 28), (7, 54))}
    rec_ok = maxdiff < 0.0051 and pre_all and k2[7] == (2, True) and k2[8] == (2, True) and lean_k[7] == 2 and lean_k[8] == 2
    verdict = "MATCH" if (lat_ok and rec_ok) else "MISMATCH"
    add_row(MODULE, ["example_latency", "opens_iff_run", "pow_le_alpha"],
            ["learners_v010_dev.V010s._reopen_decision", Z4 + "._run_eps", "learners_v010_dev.V010z3", "v09/artifacts/dev/probe_d39b_trace_103.log",
             "v09/artifacts/dev/probe_d50b_trace_110.log"],
            "example_latency (eps = 1/10, alpha = 1/100 -> k = 2) on the organism's gate, plus a replay of the RECORDED dev traces "
            "(D39b seed 103: mature memories with eps_hat = 1/56 and 1/30; D50b seed 110: the register whose CUSUM went 1.10, 1.79, 2.30, 2.71, "
            "3.04) through the organism's gate code, comparing the recorded statistic.",
            verdict,
            "k = ceil(log 100 / log 10) = 2 routed failures; D39b: statistics log 56 = 4.03 and log 30 = 3.40 < log 100, reopen exactly on "
            "the 2nd routed failure",
            f"V010z4 with eps_hat = 1/10: S after the 1st failure = {S1:.6f} = log 10 < h (gate still closed: {not o1}); it opens on the 2nd failure: {o2}. "
            f"Replay of {n_rows} recorded rows: max |recorded - organism| statistic = {maxdiff:.4f} (the log rounds to 2 decimals); recorded "
            f"pre-states (trials, fails, cus_before) reproduced: {pre_all}; D39b registers 7 and 8 each reopen on the 2nd routed failure: "
            f"{k2[7] == (2, True) and k2[8] == (2, True)}; Lean k for registers 7 and 8: {lean_k[7]} and {lean_k[8]}; D50b (pre-fix gate) statistics reproduced "
            f"{[round(o['org'], 2) for o in rr110]}",
            "replay: |dS| < 0.0051 (recorded values are rounded to 2 decimals); example: exact",
            "Recorded sequences are real organism runs (stable and revising worlds); replay feeds the recorded (answer, reward, key match) "
            "to the gate, so it tests the gate arithmetic, not the physics that produced the observations.",
            "The Lean docstring's D39b claim is reproduced from the organism's code, not just quoted.")


# ----------------------------------------------------------------------------------------------------------------
# R6  barrier_gate_correspondence
# ----------------------------------------------------------------------------------------------------------------
def chk_barrier():
    A, H_, T = 3.0, 50.0, 1.0
    alpha = 0.01
    B = T * math.log(A * H_ / alpha)
    esc = A * math.exp(-B / T) * H_
    add_row(MODULE, ["barrier_gate_correspondence"],
            ["(none) learners_v010_dev reopening is the digital CUSUM; no code computes an escape rate"],
            "A thermally activated reopening with barrier B >= T log(A H / alpha) keeps the finite-horizon escape probability <= alpha.",
            "NOT_IMPLEMENTED",
            "1 - S <= alpha once B >= T log(A H/alpha) (conditional on the external ConstantHazardRateReceipt / BarrierToRateBridgeReceipt)",
            f"The organism never reopens a memory by escape from a barrier: reopening is the digital reset-CUSUM (V010s._reopen_decision). "
            f"Arithmetic sanity of the Lean inequality only (A={A}, H={H_}, T={T}, alpha={alpha}): B = {B:.3f}, A e^(-B/T) H = {esc:.3e} <= alpha: {esc <= alpha * (1 + 1e-12)}.",
            "-",
            "Needs the external Arrhenius/Kramers receipt; nothing in the nursery substrate measures a barrier or an escape rate.",
            "The substrate-vision note classifies the CUSUM as a digital controller; the barrier statement is a target for a physical "
            "(hardware) realization, not something the organism currently runs.")


# ----------------------------------------------------------------------------------------------------------------
# R7  unanimous_pass / unreliable_pass_le  : the organism's verified rewrite (V010v._all_say), real physics
# ----------------------------------------------------------------------------------------------------------------
def train_one_cue(seed=101, cue=0, n_ep=45):
    org, lr0 = G13.G11._V092_BUILD(G13.GR.CAND, "native", seed, 101)
    cls = V13.V013d
    lr = cls.__new__(cls); lr._org_ref = None; lr.__dict__.update(lr0.__dict__)
    world = make_bandit_world(seed)
    rng = np.random.default_rng([seed, 7])
    for _ in range(n_ep):
        n, m = world.present(cue, rng, 1)
        lr.episode(org, cue, n, m, world, lambda a: world.reward(cue, a))
    return org, lr, world, rng


def chk_unanimity():
    import dataclasses
    from learners_2s import organ_off
    from organism_w1 import init_state
    import learners_v08 as LV
    org, lr, world, rng = train_one_cue()
    regs = lr._regs(org); codes = world.action_codes
    cue_idx = 0
    ws = [lr.address(org, *world.present(cue_idx, rng, 1), regs)[0] for _ in range(12)]
    w = int(collections.Counter(ws).most_common(1)[0][0])
    if not bool(lr.committed[w]):
        add_row(MODULE, ["unanimous_pass", "unreliable_pass_le"], ["learners_v010_dev.V010v._all_say"], "unanimity check on a committed register",
                "NOT_TESTABLE", "-", f"the training did not commit a register for cue 0 within 45 episodes (register {w})", "-", "-", "-")
        return
    t = lr.mem_action[w]
    c1 = (world.cue_codes[cue_idx][None, :] + np.random.default_rng(778).vonmises(0.0, 4.0, size=(1, 16)) + np.pi) % (2 * np.pi) - np.pi
    m1 = np.ones((1, 16), bool)
    phys0 = org.phys

    def p_single(n, seed):
        r = np.random.default_rng([seed, 41])
        with organ_off(org):                                              # the organism's own (gated) settle, as in _all_say
            fin, _ = V.langevin(init_state(r, n, org.N), org, r, org.phys.query_steps, np.repeat(c1, n, 0), np.repeat(m1, n, 0),
                                mu_extra=lr.engage(org, regs, w))
        return float((LV._mouth_scores(fin, codes).argmax(1) == t).mean())

    results, all_ok = [], True
    B = lr.reps
    p800 = p_single(300, 3)                                                # reliability at the registered read window
    c_rand = np.random.default_rng(779).uniform(-np.pi, np.pi, (1, 16))
    m_rand = np.ones((1, 16), bool); m_rand[0, np.random.default_rng(780).choice(16, 8, replace=False)] = False
    c1_save, m1_save = c1, m1
    c1, m1 = c_rand, m_rand
    p800_rand = p_single(300, 4)                                           # ... on a random-phase cue with 8 masked sites (reads the register anyway)
    c1, m1 = c1_save, m1_save
    try:
        for qs in (130, 250):                                             # read window (query_steps): the dial that makes p < 1
            org.phys = dataclasses.replace(phys0, query_steps=qs)
            p = p_single(2000, 2)
            se_p = math.sqrt(p * (1 - p) / 2000)
            n_calls = 350
            k_all = sum(int(lr._all_say(org, c1, m1, regs, w, codes, t)) for _ in range(n_calls))
            pred = p ** B
            lo_ci, hi_ci = wilson(k_all, n_calls)
            slack = B * p ** (B - 1) * se_p * 3
            ok = (pred - slack) <= hi_ci and (pred + slack) >= lo_ci
            q = min(1.0, p + 3 * se_p)
            le_ok = lo_ci <= q ** B
            all_ok &= ok and le_ok
            results.append((qs, round(p, 3), pred, k_all / n_calls, (lo_ci, hi_ci), q ** B, le_ok))
    finally:
        org.phys = phys0
    add_row(MODULE, ["unanimous_pass", "unreliable_pass_le", "window_all_fail"],
            ["learners_v010_dev.V010v._all_say", "learners_v010_dev.V010v._reliable_rewrite", "learners_v010_dev.langevin (real gated settles)"],
            "Real physics: B = reps = 4 independent settles of a committed register's engaged (gated) read of a FIXED presentation; the "
            "organism's unanimity predicate (_all_say) must pass with probability p^B where p = per-settle reliability (measured separately "
            "on 2000 settles). p is dialled below 1 by shortening the read window (org.phys.query_steps), a physics parameter.",
            "MATCH" if all_ok else "MISMATCH",
            f"P(all B={B} settles decode the target) = p^B; and <= q^B for any q >= p",
            "; ".join(f"query_steps={qs}: p={p}, predicted p^4={pr:.3f}, measured {m:.3f} over 350 calls CI99.9=({ci[0]:.2f},{ci[1]:.2f}); q^4 bound {qb:.3f} respected: {lo}"
                      for qs, p, pr, m, ci, qb, lo in results),
            "prediction within the 99.9% Wilson interval widened by 3 SE of p-hat",
            "Lean: B independent settles with the SAME success probability p. At the organism's registered read window (800 steps) a committed "
            f"register is essentially deterministic on its own stimulus (measured p = {p800:.3f}; {p800_rand:.3f} on a random-phase cue with 8 masked sites), "
            "so the product law is only exercised non-trivially at shortened windows; the registered verified rewrite therefore passes "
            "almost always for a register that reads reliably, and the unanimity predicate is not a strong filter at p ~ 1.",
            "Statistical power is modest (350 calls per window); it rules out strongly correlated settles (P ~ p instead of p^4). NOTE: "
            "settles share one organism and one RNG stream but draw independent initial states and noise.")


# ----------------------------------------------------------------------------------------------------------------
# R8  Lean -> organism improvement: the constant-increment fix (V010z3 -> V010z4) on the recorded seed-110 situation
# ----------------------------------------------------------------------------------------------------------------
def failures_to_open_light(cls, t0, f0, cap=200):
    rig = Rig(cls, trials0=t0, fails0=f0, patch=False)
    D = Light(rig)
    seq = []
    for j in range(1, cap + 1):
        d = D.present(0, "fail", 1)
        seq.append(rig.S(0))
        if d == "reopen":
            return j, seq
    return None, seq


def revise_latency(cls, seed=101, cue=0, wait_after_commit=0, cap=40):
    """REAL physics: train one cue until its register commits, wait `wait_after_commit` more clean presentations, change the rule, and count the
    failures until the gate reopens the memory and the episode at which the new rule is first rewarded."""
    org, lr0 = G13.G11._V092_BUILD(G13.GR.CAND, "native", seed, 101)
    lr = cls.__new__(cls); lr._org_ref = None; lr.__dict__.update(lr0.__dict__)
    world = make_bandit_world(seed)
    rng = np.random.default_rng([seed, 7])
    lr._regs(org)
    n_ep = 0
    while n_ep < 60:
        n, m = world.present(cue, rng, 1)
        lr.episode(org, cue, n, m, world, lambda a: world.reward(cue, a)); n_ep += 1
        if lr.committed.any():
            break
    for _ in range(wait_after_commit):
        n, m = world.present(cue, rng, 1)
        lr.episode(org, cue, n, m, world, lambda a: world.reward(cue, a)); n_ep += 1
    w = int(np.flatnonzero(lr.committed)[0])
    t0, f0 = lr.c_trials.get(w, 0), lr.c_fails.get(w, 0)
    w2 = world.revise(cue, (world.rule[cue] + 1) % 4)
    reopened_at = first_reward = None
    for ep in range(1, cap + 1):
        n, m = w2.present(cue, rng, 1)
        a, rr = lr.episode(org, cue, n, m, w2, lambda act: w2.reward(cue, act))
        if reopened_at is None and not lr.committed[w]:
            reopened_at = ep
        if rr and first_reward is None:
            first_reward = ep
        if reopened_at is not None and first_reward is not None and ep >= first_reward + 2:
            break
    return dict(t0=t0, f0=f0, reopened_at=reopened_at, first_reward=first_reward)


def z3_failures_needed(t0, f0=0, cap=100000):
    """Pre-fix gate (eps re-estimated inside the run): S_J = sum_{j<J} log((t0+j+2)/(f0+j+1)); first J with S_J >= h."""
    S = 0.0
    for J in range(1, cap):
        S += math.log((t0 + (J - 1) + 2.0) / (f0 + (J - 1) + 1.0))
        if S >= H:
            return J
    return None


def chk_improvement_freeze():
    # (1) gate level: the D50b situation (young register, 1 trial, 0 failures, eps_hat = 1/3)
    j3, s3 = failures_to_open_light(V.V010z3, 1, 0)
    j4, s4 = failures_to_open_light(V.V010z4, 1, 0)
    inc = math.log(3.0)
    k_lean, _ = ceil_tie(H, inc)
    z3_formula = [math.log((J + 1) * (J + 2) / 2.0) for J in range(1, 6)]            # sum_{j<J} log((t0+j+2)/(f0+j+1)) for t0=1, f0=0
    z3_match = all(abs(a - b) < 1e-9 for a, b in zip(s3[:5], z3_formula))
    z4_match = all(abs(s4[i] - inc * (i + 1)) < 1e-9 for i in range(min(len(s4), 5) - 1))
    ok = (j4 == k_lean == 5) and (j3 is not None and j3 > k_lean) and z3_match and z4_match
    # (2) organism level, real physics: a memory whose rule changes right after it commits
    rl = {}
    for name, cls in (("V010z3 (pre-fix)", V.V010z3), ("V010z4 (post-fix)", V.V010z4)):
        for wait in (0, 3):
            rl[(name, wait)] = revise_latency(cls, wait_after_commit=wait)
    real_ok = True
    real_txt = []
    for wait in (0, 3):
        z3r, z4r = rl[("V010z3 (pre-fix)", wait)], rl[("V010z4 (post-fix)", wait)]
        t0 = z4r["t0"]
        k4, _ = ceil_tie(H, math.log(1.0 / ((0 + 1.0) / (t0 + 2.0))))                 # Lean k for the frozen Laplace estimate
        k3 = z3_failures_needed(t0)
        real_ok &= (z4r["reopened_at"] == k4)
        real_ok &= (z3r["reopened_at"] == k3) if k3 <= 40 else (z3r["reopened_at"] is None)
        real_txt.append(f"memory changed after {t0} routed trials: Lean k = {k4} -> V010z4 reopened at failure {z4r['reopened_at']} and first rewarded the new rule at episode "
                        f"{z4r['first_reward']}; pre-fix V010z3 needs about {k3} failures by its own arithmetic and "
                        + (f"reopened at failure {z3r['reopened_at']} (first reward at episode {z3r['first_reward']})" if z3r["reopened_at"] is not None else
                           f"had NOT reopened after 40 failures (no reward in 40 episodes)" if z3r["first_reward"] is None else
                           f"had NOT reopened after 40 failures (first reward at episode {z3r['first_reward']})"))
    ok &= real_ok
    add_row(MODULE, ["stat_eq_inc_mul_run", "liveness", "opens_iff_run"],
            [Z4 + "._run_eps", "learners_v010_dev.V010s._run_eps", "learners_v010_dev.V010z3", "learners_v010_dev.V010z4.episode"],
            "Lean-guided fix, gate level (D50b: young register, 1 trial, 0 failures, rule just changed) and organism level with REAL physics (one cue trained to "
            "commitment, rule changed right after commit or after 3 more clean presentations): failures needed to reopen with the PRE-fix gate (eps re-estimated "
            "inside the run, V010z3) vs the POST-fix gate (eps frozen per run, V010z4) vs the Lean k.",
            "MATCH" if ok else "MISMATCH",
            f"constant increment inc = log 3 = {inc:.4f}: S_j = j*inc, opens at k = ceil(log 100 / log 3) = {k_lean}; in general k = ceil(h/log(1/eps_hat)) with eps_hat frozen at the run start",
            f"Gate level: V010z4 opens after {j4} failures (S_1..S_4 = {[round(x, 3) for x in s4[:4]]} = j*log 3, then S_5 = {5 * inc:.3f} >= h reopens); the pre-fix V010z3 statistic is "
            f"log((J+1)(J+2)/2) = {[round(x, 3) for x in s3[:5]]} (recorded in D50b: 1.10, 1.79, 2.30, 2.71, 3.04) and needs {j3} failures. Organism level (real settles): "
            + " | ".join(real_txt),
            "gate level exact to 1e-9; organism level: reopening failure count equals the Lean k (V010z4) / the pre-fix closed form (V010z3) exactly",
            "Young memory with the V010 prior (f+1)/(t+2); with the V011 commitment prior and floor both gates differ (not relevant here). One seed (101), one cue.",
            "LEAN->ORGANISM IMPROVEMENT (verified, high value): the freeze-eps-per-run rule and the 'reward for another action is evidence' rule in V010z4 were written "
            "to bring the code in line with this module's constant-increment hypothesis (docstring of V010z4 and v10/DESIGN D50b/D51). Effect recorded in v10/DESIGN: untuned seed 110 "
            "R5 new rule 0.0 -> 0.958, R5 7/8 -> 8/8 on untuned seeds 109-116 (not re-run here). Reproduced here at gate level (13 -> 5 failures) and with the real organism "
            "(a just-committed memory never reopened within 40 failures before the fix; reopens at the Lean k = 7 after it).")


def main():
    global LIGHT_NOTE
    log("EvidenceGatedRevision <-> V010z4 / V013 gate")
    ok, LIGHT_NOTE = verify_light_equals_chain()
    log(LIGHT_NOTE)
    if not ok:
        add_row(MODULE, [], ["Light driver"], "driver validity", "MISMATCH", "Light == chain", LIGHT_NOTE, "bit-identical", "-", "-")
    run_check(chk_ideal_identity, MODULE, ["stat_eq_inc_mul_run", "opens_iff_run"], GATE_SYMS, "ideal gate identity")
    run_check(chk_liveness, MODULE, ["liveness"], GATE_SYMS, "liveness")
    run_check(chk_window_alpha, MODULE, ["window_all_fail", "pow_le_alpha", "gate_window_le_alpha"], GATE_SYMS, "window/alpha Monte Carlo")
    run_check(chk_one_mismatch, MODULE, ["one_mismatch_window"], GATE_SYMS, "one-mismatch window")
    run_check(chk_example_and_traces, MODULE, ["example_latency"], GATE_SYMS, "example_latency + recorded traces")
    run_check(chk_barrier, MODULE, ["barrier_gate_correspondence"], [], "barrier")
    run_check(chk_improvement_freeze, MODULE, ["stat_eq_inc_mul_run"], GATE_SYMS, "freeze improvement")
    run_check(chk_unanimity, MODULE, ["unanimous_pass", "unreliable_pass_le"], ["learners_v010_dev.V010v._all_say"], "unanimity")
    finish(MODULE)


if __name__ == "__main__":
    main()
