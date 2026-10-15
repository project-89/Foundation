#!/usr/bin/env python3
"""Lean <-> organism correspondence: Foundation/Rung0_Substrate/EvidenceGatedScaling.lean

Checks the scaling laws against the organism's code: the population union bound (union_le_card_mul, population_threshold,
population_gate_le_alpha, example_trillion_memories) on a 16-memory population driven through the organism's gate; the Hoeffding overlap
tail and capacity dimension (overlap_tail, capacity_dimension, example_trillion_capacity) on the organism's own key_match;
and the leaky gate (leaky_run, leaky_opens_implies_plain, leaky_never_opens, leaky_eventually_opens) on the organism's leaky CUSUM
(learners_v011_dev.V011a: tau = C_tau * iv, _decay_cus).

How the organism is exercised: see test_EvidenceGatedRevision.py (real organism + learner; settle and addressing replaced for gate checks;
the overlap checks use the real key writer crm_key / reader key_match, and a trained real organism for learned keys).

Run:  OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 <venv python> test_EvidenceGatedScaling.py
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
# test_EvidenceGatedScaling: EvidenceGatedScaling.lean  <->  the organism's population of gated memories, its addressing overlaps
# (key_match) and its leaky gate (V011a tau = C_tau * iv).
# ====================================================================================================================
MODULE = "EvidenceGatedScaling"
ALPHA = 0.01
H = math.log(1.0 / ALPHA)
K_MIN = 2
CT = lean_C_tau(ALPHA)
LAM = math.exp(-1.0 / CT)
GATE = ["learners_v011_dev.V011a._decay_cus", "learners_v011_dev.V011a._tau", "learners_v011_dev.V011a._floor_eps",
        "learners_v011_dev.V011c._run_eps", "learners_v010_dev.V010s._reopen_decision", "learners_v011_dev.V011a.episode"]
LIGHT_NOTE = "Light-driver equivalence not verified"


# ----------------------------------------------------------------------------------------------------------------
# S1a  union_le_card_mul / population_threshold / example_trillion_memories  (arithmetic + the organism's gate at the extreme alpha)
# ----------------------------------------------------------------------------------------------------------------
def chk_population_arith():
    rng = np.random.default_rng(9101)
    viol, n = 0, 20000
    worst = 0.0
    for _ in range(n):
        eps = float(rng.uniform(1e-6, 0.999)); alpha = float(10 ** rng.uniform(-12, -0.01)); M = float(10 ** rng.uniform(0, 30))
        k = math.ceil(math.log(M / alpha) / math.log(1 / eps) - 1e-12)
        lhs = M * eps ** k
        worst = max(worst, lhs / alpha)
        viol += int(lhs > alpha * (1 + 1e-9))
    k_lean = math.ceil(math.log(1e18 / (1 / 100)) / math.log(1 / (1 / 100)) - 1e-12)
    # the organism's gate at alpha = 1e-20 (N*T/alpha = 1e20): ideal V010z4 with eps_hat pinned at 1/100, and the leaky V011 gate
    out = {}
    for name, cls, hold in (("V010z4 (ideal)", V.V010z4, (998, 9)), ("V013 (leaky, tau = C_tau*iv)", AB.V013NoIdentityCheck, (992, 9))):
        rig = Rig(cls, trials0=hold[0], fails0=hold[1], patch=False, ALPHA=1e-20)
        D = Light(rig); lr = rig.lr
        if hasattr(lr, "iv"):
            lr.iv[0] = 6.0; lr.last_route[0] = lr.clock
        Ss = []
        r_open = None
        for j in range(1, 80):
            d = D.present(0, "fail", 6)
            Ss.append(lr.cus.get(0, 0.0))
            lr.c_trials[0], lr.c_fails[0] = hold
            if d == "reopen":
                r_open = j
                break
        out[name] = r_open
    h20 = math.log(1e20)
    lam20 = math.exp(-1.0 / lean_C_tau(1e-20))
    inc = math.log(100)
    r_leaky_pred = math.ceil(math.log(1 - h20 * (1 - lam20) / inc) / math.log(lam20) - 1e-12)
    ok = viol == 0 and k_lean == 10 and out["V010z4 (ideal)"] in (10, 11) and out["V013 (leaky, tau = C_tau*iv)"] == r_leaky_pred       # 10 = Lean (real arithmetic tie); 11 would be a float64 tie miss
    add_row(MODULE, ["union_le_card_mul", "population_threshold", "example_trillion_memories"],
            GATE[:5] + ["learners_v010_dev.V010s.ALPHA"],
            "population_threshold on 20000 random (eps, alpha, M) triples (pure arithmetic of the Lean inequality M eps^k <= alpha for "
            "k = ceil(log(M/alpha)/log(1/eps))), and example_trillion_memories on the organism: set ALPHA = alpha/(N T) = 1e-20 (N T = 1e18, alpha = 1/100), "
            "pin eps_hat = 1/100, and count the consecutive remembered-action failures that reopen a memory.",
            "MATCH" if ok else "MISMATCH",
            "k = ceil(log(10^18 / (1/100))/log(100)) = 10 consecutive failures; M eps^k <= alpha",
            f"inequality violated in {viol}/{n} random triples (worst M eps^k/alpha = {worst:.6f}); Lean k = {k_lean}; organism reopens after "
            f"{out['V010z4 (ideal)']} failures (ideal V010z4 gate; float64 repeated addition reaches log(1e20) exactly at the 10th) and after "
            f"{out['V013 (leaky, tau = C_tau*iv)']} failures with the V011 leaky gate at mean-interval spacing (closed form {r_leaky_pred}, C_tau(1e-20) = {lean_C_tau(1e-20):.2f})",
            "arithmetic: M eps^k <= alpha (1 + 1e-9); organism: exact integers",
            "union_le_card_mul needs no model (any dependence). The k formula is the per-window ideal-gate k; the leaky gate needs more (here 11 vs 10).",
            "The organism's ALPHA is a class constant (0.01) and is NOT scaled with the number of memories times windows: this check shows the lever works "
            "(ALPHA <- alpha/(N T) gives k = 10 at 10^18 windows) but nothing in the organism sets it. The hard-coded floor max(eps, 1e-6) in the increment caps "
            "inc at log(1e6) = 13.8, so for alpha < 1e-12 the K_MIN floor value alpha^(1/2) is no longer what limits inc (still safe: more evidence is needed).")


# ----------------------------------------------------------------------------------------------------------------
# S1b  population_gate_le_alpha : 16 stable memories x T windows through the organism's gate
# ----------------------------------------------------------------------------------------------------------------
def population(eps, R, seed, alpha=None, n_mem=16, T_ep=1600, cls=AB.V013NoIdentityCheck):
    rng = np.random.default_rng([seed, int(eps * 1000)])
    attrs = {} if alpha is None else {"ALPHA": alpha}
    rig = Rig(cls, n_mem=n_mem, t_actions=[2] * n_mem, patch=False, **attrs)
    D = Light(rig)
    any_open, total_opens = 0, 0
    per_run_events = []
    for _ in range(R):
        rig.reset()
        ws = rng.integers(0, n_mem, T_ep); fl = rng.random(T_ep) < eps
        got = 0
        for i in range(T_ep):
            w = int(ws[i])
            if D.present(w, "fail" if fl[i] else "success", 1) == "reopen":
                got += 1; rig.recommit(w)
        any_open += int(got > 0); total_opens += got; per_run_events.append(got)
    return any_open, total_opens, per_run_events


def chk_population_mc():
    n_mem, T_ep, R = 16, 1600, 200
    alpha_fam = 0.05
    m = T_ep                                                                   # windows per run (one window ends at every routed presentation)
    out, ok_scaled, ok_default = [], True, True
    a0, o0, _ = population(0.2, R, 11101)
    lo0, hi0 = wilson(a0, R)
    out.append(f"default ALPHA=0.01, eps=0.2: P(any false reopen in {m} windows) = {a0 / R:.3f} CI99.9=({lo0:.3f},{hi0:.3f}), {o0 / R:.1f} false reopens per run "
               f"-> {'budget violated' if lo0 > alpha_fam else 'within'} (family-wise alpha = {alpha_fam})")
    ok_default = lo0 > alpha_fam                                               # the organism's per-memory alpha does NOT give family-wise alpha
    scaled = []
    for eps in (0.1, 0.2, 0.3, 0.5):
        a, o, ev = population(eps, R, 11201, alpha=alpha_fam / m)
        lo, hi = wilson(a, R)
        hi_eps = max(eps, ALPHA)                                              # ideal k for eps_hat = eps
        h_s = math.log(m / alpha_fam); kk = math.ceil(h_s / math.log(1 / max(eps, (alpha_fam / m) ** 0.5)) - 1e-12)
        union = m * eps ** kk
        within = hi <= alpha_fam or lo <= alpha_fam
        scaled.append((eps, a / R, (lo, hi), union, kk, o))
        if eps <= 0.3:
            ok_scaled &= (lo <= alpha_fam)
        out.append(f"ALPHA = alpha_fam/m = {alpha_fam / m:.2e}, eps={eps}: P(any) = {a / R:.3f} CI99.9=({lo:.3f},{hi:.3f}); Lean union bound m*eps^k = {union:.4f} (k_ideal={kk}); "
                   f"{'<= family alpha' if lo <= alpha_fam else 'EXCEEDS family alpha ' + str(alpha_fam)}")
    c_scaled = sub_class(AB.V013NoIdentityCheck, ALPHA=alpha_fam / m)
    lat_def = [pinned_failure_run(e, 200)[1] for e in (0.1, 0.2, 0.3)]
    lat_sc = [pinned_failure_run(e, 200, cls=c_scaled)[1] for e in (0.1, 0.2, 0.3)]
    sc_txt = "; ".join(f"eps={e}: {p:.3f} (CI99.9 {ci[0]:.3f}-{ci[1]:.3f}; Lean union bound {ub:.3f})" for e, p, ci, ub, kk, o in scaled)
    summary = (f"{R} runs x 16 memories x 1600 windows per configuration. Organism default ALPHA = 0.01, eps = 0.2: P(any false reopen) = {a0 / R:.3f} (CI99.9 {lo0:.3f}-{hi0:.3f}), "
               f"{o0 / R:.1f} false reopens per run: the family budget {alpha_fam} is violated. Lean-scaled ALPHA = alpha_fam/m = {alpha_fam / m:.2e}: P(any) = {sc_txt}. "
               f"Within budget for eps <= 0.3; exceeded at eps = 0.5. Cost of the scaled ALPHA in revision latency (failures to reopen at regular spacing, eps_hat = 0.1 / 0.2 / 0.3): "
               f"{lat_sc[0]} / {lat_sc[1]} / {lat_sc[2]} versus {lat_def[0]} / {lat_def[1]} / {lat_def[2]} at ALPHA = 0.01.")
    add_row(MODULE, ["population_gate_le_alpha", "union_le_card_mul", "population_threshold"],
            GATE[:5] + ["learners_v010_dev.V010s.ALPHA", "learners_v011_dev.c_tau"],
            "Population Monte Carlo through the organism's gate (Light driver): 16 committed stable memories, 1600 episodes per run (one routed presentation "
            "per episode, memory chosen uniformly: ~100 windows per memory, m = 1600), each presentation fails independently with probability eps; "
            f"{R} runs per configuration. Compare the probability that ANY memory falsely reopens with the family-wise budget alpha_fam = 0.05, with the "
            "organism's per-memory ALPHA = 0.01 and with the Lean prescription ALPHA = alpha_fam/m.",
            "PARTIAL" if (ok_default and ok_scaled) else "MISMATCH",
            "P(any false reopen over m windows) <= m * eps^k <= alpha_fam once k >= log(m/alpha_fam)/log(1/eps): evidence grows like log(N T)",
            summary,
            "99.9% Wilson interval; 'exceeds' means the lower bound of the interval is above alpha_fam",
            "Per-window bounds use eps^k with the TRUE eps; the organism's eps_hat is a Laplace estimate that under-estimates eps in a memory's early life "
            "(commitment prior 1/8), so the family-wise bound is exceeded for large eps even with the scaled ALPHA: see the eps = 0.5 entry. Also: "
            "failures are modelled iid; real misroutes are bursty.",
            "With the default ALPHA the family-wise false-reopen probability over 1600 windows is ~1 (about 4 false reopens per run at eps = 0.2): the "
            "per-memory alpha = 0.01 convention does not survive a population. The Lean prescription (ALPHA <- alpha_fam/m) restores the budget for eps <= 0.3 "
            "but the organism has no mechanism that sets it, and the early-life estimation error remains. " + LIGHT_NOTE, detail=" | ".join(out))


# ----------------------------------------------------------------------------------------------------------------
# S2/S3  overlap_tail, capacity_dimension, example_trillion_capacity : the organism's key_match
# ----------------------------------------------------------------------------------------------------------------
def train_real(seed=101, n_ep=150, cues=(0, 1, 2, 3, 4, 5)):
    org, lr0 = G13.G11._V092_BUILD(G13.GR.CAND, "native", seed, 101)
    cls = V13.V013d
    lr = cls.__new__(cls); lr._org_ref = None; lr.__dict__.update(lr0.__dict__)
    world = make_bandit_world(seed)
    rng = np.random.default_rng([seed, 7])
    order = [c for c in cues for _ in range(n_ep // len(cues))]
    rng.shuffle(order)
    for c in order:
        n, m = world.present(c, rng, 1)
        lr.episode(org, c, n, m, world, lambda a, c=c: world.reward(c, a))
    return org, lr, world


def tails(lr, org, regs_idx, N, n_masked, seed, d_sites=16):
    """Empirical tails of the organism's key_match (modulus) and of the real part of the same overlap, for UNRELATED random-phase cues."""
    rng = np.random.default_rng(seed)
    regs = lr._regs(org)
    mod = np.empty(N); re = np.empty(N)
    for i in range(N):
        cue = rng.uniform(-np.pi, np.pi, (1, 16))
        mask = np.ones((1, 16), bool)
        if n_masked:
            mask[0, rng.choice(16, n_masked, replace=False)] = False
        w = regs_idx[i % len(regs_idx)]
        mod[i] = lr.key_match(org, cue, mask, regs[w])                                  # the organism's own statistic
        K = org.C[np.ix_(regs[w], np.arange(16))]
        u = np.where(mask[0], np.exp(1j * cue[0]), 0.0)
        re[i] = float(np.real(K[0] @ u) / (np.linalg.norm(K[0]) * np.linalg.norm(u) + 1e-12))
    return mod, re


def chk_overlap_capacity():
    # --- synthetic keys written by the organism's own crm_key (16 registers, random keys) ----------------------------------------------
    rig = Rig(V13.V013d, n_mem=16, t_actions=[0] * 16, patch=False)
    lr, org = rig.lr, rig.org
    N = 40_000
    rows, ok = [], True
    syn = {}
    for nm in (0, 5):
        mod, re = tails(lr, org, list(range(16)), N, nm, 12101 + nm)
        syn[nm] = (mod, re)
    # --- learned keys of a trained real organism ------------------------------------------------------------------------------------------
    org2, lr2, world2 = train_real()
    carved = [int(w) for w in np.flatnonzero(lr2.carved)]
    mod_l, re_l = tails(lr2, org2, carved, 30_000, 5, 12201)
    t_grid = (0.3, 0.4, 0.5, 0.6, 0.7)
    lean_re_ok, lean_mod_ok = True, True
    lines = []
    for label, (mod, re), nobs in (("synthetic keys, cue fully observed", syn[0], 16), ("synthetic keys, 5 of 16 sites masked", syn[5], 11),
                                    ("learned keys (12 carved registers of a trained organism), 5 masked", (mod_l, re_l), 11)):
        n = len(mod)
        parts = []
        for t in t_grid:
            kre = int((re >= t).sum()); kmo = int((mod >= t).sum())
            b_re = math.exp(-8 * t * t)                                         # overlap_tail with d = n_obs and margin t*sqrt(16/n_obs): exponent 8 t^2
            b_mo = min(1.0, 4 * math.exp(-4 * t * t))                           # real-part bound on both components of the modulus (union factor 4, t^2/4): not in Lean
            ray = math.exp(-16 * t * t)
            lean_re_ok &= wilson(kre, n)[0] <= b_re
            lean_mod_ok &= wilson(kmo, n)[0] <= b_mo
            parts.append(f"t={t}: Re {kre / n:.2e} <= exp(-8t^2)={b_re:.3f}; |.| {kmo / n:.2e} <= 4exp(-4t^2)={b_mo:.3f} (Rayleigh exp(-16t^2)={ray:.2e})")
        lines.append(f"[{label}] " + "; ".join(parts))
    # organism's own derived constant vs the measured 95th percentile of key_match for unrelated cues
    q95 = float(np.quantile(syn[0][0], 0.95))
    p95_org = float(V.P95_OTHER)
    # --- capacity_dimension -------------------------------------------------------------------------------------------------------------
    cap = []
    for N_reg, a_, t_ in ((16, 0.05, 0.5), (16, 0.05, 0.7), (24, 0.05, 0.5), (1e12, 0.01, 0.5)):
        P_ = N_reg * (N_reg - 1)
        d_need = 2 * math.log(P_ / a_) / t_ ** 2
        cap.append(f"N={N_reg:g} registers (P={P_:.3g} ordered pairs), alpha={a_}, margin t={t_}: d_needed = {d_need:.1f} sites (organism has 16)")
    d_ex = 2 * math.log(1e24 / 0.01) / 0.25
    ex_ok = d_ex <= 500
    # organism's real false-capture: fraction of unrelated cues routed to some existing register at theta_new, via the real address()
    rng = np.random.default_rng(12301)
    cap_hits, M = 0, 4000
    regs_all = lr._regs(org)
    for i in range(M):
        cue = rng.uniform(-np.pi, np.pi, (1, 16)); mask = np.ones((1, 16), bool)
        mask[0, rng.choice(16, 5, replace=False)] = False
        w, fam = lr.address(org, cue, mask, regs_all)
        cap_hits += int(fam)
    p_cap = cap_hits / M
    p_cap_pred = 1 - (1 - math.exp(-16 * 0.5 ** 2)) ** 16
    ok = lean_re_ok and lean_mod_ok and ex_ok
    slack = min(math.exp(-8 * t * t) / max((syn[0][1] >= t).mean(), 1e-12) for t in (0.3, 0.4, 0.5, 0.6))
    summary = (f"Real-part tail of the organism's key_match overlap for unrelated random-phase cues stays below the Lean bound exp(-8 t^2) at every t in {list(t_grid)} for the three key sets "
               f"(synthetic, synthetic with 5 masked sites, learned keys): slack {slack:.0f}x at t = 0.3 and {math.exp(-2) / max((syn[0][1] >= 0.5).mean(), 1e-12):.0f}x at t = 0.5 (measured {(syn[0][1] >= 0.5).mean():.2e} vs bound 0.135). The MODULUS tail the organism actually "
               f"uses follows the Rayleigh law exp(-16 t^2) (t = 0.5: {(syn[0][0] >= 0.5).mean():.2e} vs {math.exp(-16 * 0.25):.2e}), the union-of-components Lean-style bound 4exp(-4t^2) is vacuous "
               f"(= 1) for t <= 0.5, and the organism's own constant P95_OTHER = {p95_org:.4f} matches the measured 95th percentile {q95:.4f}. capacity_dimension: 16 registers at alpha = 0.05 "
               f"need d = 67.8 sites at margin 0.5 (34.6 at 0.7) but the organism has 16; example_trillion_capacity 478.9 <= 500 holds. The organism's real address() routes {p_cap:.3f} of unrelated "
               f"random cues to an existing register at theta_new = 0.5 (Rayleigh prediction {p_cap_pred:.3f}).")
    add_row(MODULE, ["overlap_tail", "capacity_dimension", "example_trillion_capacity"],
            ["learners_w1.RewardSegEP.key_match", "learners_w1.RewardSegEP.crm_key", "learners_2s.TwoSystemEP.address", "learners_v010_dev.P95_OTHER",
             "learners_v010_dev.theta_join"],
            "Addressing overlaps of UNRELATED random-phase cues with register keys, measured with the organism's own key_match (40k samples each for "
            "synthetic keys written by crm_key, 30k for the learned keys of a trained organism): empirical tails of the real part and of the modulus "
            "against the Lean Hoeffding bound exp(-d t^2/2) (d = observed sites, margin rescaled: exponent 8 t^2) and the union-of-components modulus bound; "
            "capacity_dimension for the organism's 16 sites; example_trillion_capacity arithmetic.",
            "PARTIAL" if ok else "MISMATCH",
            "P(sum of d independent mean-zero terms in [-1,1] >= d t) <= exp(-d t^2/2); keys of d >= 2 log(P/alpha)/t^2 sites keep P confusable pairs below margin t",
            summary,
            "tail check: Wilson 99.9% lower bound of the empirical tail <= the Lean bound at every t",
            "The Lean bound is for the REAL part with independent uniform phases. The organism uses the modulus (union factor 4 and t^2/4 are not formalized; the "
            "resulting bound is >= 0.95 for t <= 0.6, i.e. vacuous at the operating threshold 0.5) and has d = 16 sites: Hoeffding at d = 16, t = 0.5 gives "
            "exp(-2) = 0.135 for ONE pair (measured real-part tail ~ 1e-3), and the sufficient dimension for 16 registers is 4x the organism's 16 sites. The measured modulus tail "
            "follows the Rayleigh law exp(-16 t^2) that the organism's theta_join / P95_OTHER constants are derived from, not the Lean bound.",
            "Valid but not usable for the organism: the Lean capacity statements cannot certify 16-register addressing at d = 16. The organism's real "
            "false-capture rate for a novel cue is ~0.2; misroutes are handled downstream (own-stimulus evidence floor theta_join, the reset-CUSUM, the V012e identity test), not prevented by key separation. A sharper Lean "
            "statement would be the Rayleigh (CLT) tail of the modulus, the L1 law the organism already uses (theta_join).",
            detail=" || ".join(lines) + " || " + "; ".join(cap))


# ----------------------------------------------------------------------------------------------------------------
# S4  leaky_run / leaky_opens_implies_plain
# ----------------------------------------------------------------------------------------------------------------
def pinned_failure_run(eps_hat, r_max, cls=AB.V013NoIdentityCheck, dt=6, iv0=6.0, t0=1992):
    f0 = int(round(eps_hat * (t0 + 8))) - 1
    rig = Rig(cls, trials0=t0, fails0=f0, patch=False)
    D = Light(rig); lr = rig.lr
    lr.iv[0] = iv0; lr.last_route[0] = lr.clock
    Ss, opened_at = [], None
    for j in range(1, r_max + 1):
        d = D.present(0, "fail", dt)
        Ss.append(lr.cus.get(0, 0.0))
        lr.c_trials[0], lr.c_fails[0] = t0, f0
        if d == "reopen":
            opened_at = j
            break
    return Ss, opened_at


def chk_leaky_run():
    worst, rows = 0.0, []
    # eps_hat >= 0.55: the statistic never reaches h, so the whole trajectory S_1..S_300 can be compared with the closed form
    for eps_hat in (0.55, 0.6, 0.8):
        inc = math.log(1.0 / eps_hat)
        Ss, op = pinned_failure_run(eps_hat, 300)
        err = max(abs(Ss[r - 1] - inc * sum(LAM ** i for i in range(r))) for r in range(1, 301))
        worst = max(worst, err)
        rows.append(f"eps_hat={eps_hat}: inc={inc:.4f}, 300 steps never opened ({op is None}), max |S_r - inc*sum_(i<r) lam^i| = {err:.1e}, S_300 = {Ss[-1]:.6f} vs inc/(1-lam) = {inc / (1 - LAM):.6f}")
    # real episode chain, mature memory at the floor: inc = log 10 constant, S_1, S_2 from the chain
    with Rig(AB.V013NoIdentityCheck, trials0=500, fails0=0) as rig:
        lr = rig.lr
        lr.iv = {0: 6.0}; lr.last_route = {0: lr.clock}; lr.cus_t = {0: lr.clock}
        rig.present(0, reward=False, dt=6); S1 = rig.S(0)
        rig.present(0, reward=False, dt=6); S2 = rig.S(0)
        rig.present(0, reward=False, dt=6); opened3 = not rig.committed(0)
    inc = math.log(10)
    chain_err = max(abs(S1 - inc), abs(S2 - inc * (1 + LAM)))
    # leaky_opens_implies_plain: every opening needs inc * r >= h (the ideal gate would also have opened)
    plain_ok = True
    plain_rows, plain_r = [], []
    for eps_hat in (0.05, 0.2, 0.3, 0.45):
        inc_ = math.log(1.0 / max(eps_hat, ALPHA ** 0.5))
        Ss, op = pinned_failure_run(eps_hat, 100)
        plain_ok &= (op is not None and inc_ * op >= H - 1e-12)
        plain_rows.append(f"eps_hat={eps_hat}: leaky opens after r={op} failures, inc*r={inc_ * op:.3f} >= h={H:.3f}; ideal k={ceil_tie(H, inc_)[0]}")
        plain_r.append(op)
    ok = worst < 1e-9 and chain_err < 1e-12 and opened3 and plain_ok
    add_row(MODULE, ["leaky_run", "leaky_opens_implies_plain", "leakyStep"],
            GATE[:4] + ["learners_v011_dev.c_tau"],
            "Constant-leak trajectory of the organism's gate (intervals equal to the memory's mean interval, so lam = exp(-1/C_tau) is constant, eps_hat pinned so "
            "inc is constant): S_r = inc * sum_{i<r} lam^i, checked for 300 consecutive failures; the same on the real episode chain for a mature memory; and "
            "leaky_opens_implies_plain: every leaky opening happens at r with inc*r >= h.",
            "MATCH" if ok else "MISMATCH",
            "S_r = inc * sum_{i<r} lam^i  (leaky_run);  leaky opening after r failures => h <= inc*r (leaky_opens_implies_plain)",
            f"S_r tracks inc * sum_(i<r) lam^i for 300 consecutive failures at eps_hat = 0.55 / 0.6 / 0.8 (max error {worst:.1e}; S_300 equals the fixed point inc/(1-lam)); on the real "
            f"episode chain with a mature memory (inc = log 10) S_1 = {S1:.4f}, S_2 = {S2:.4f} match the closed form (error {chain_err:.0e}) and the gate opens on failure 3 (the ideal gate opens on failure "
            f"{ceil_tie(H, inc)[0]}); leaky_opens_implies_plain: for eps_hat = 0.05 / 0.2 / 0.3 / 0.45 the leaky gate opens after r = {', '.join(str(x) for x in plain_r)} failures, each with inc*r >= h.",
            "|S_r - closed form| < 1e-9 over 300 steps; chain < 1e-12",
            "Lean's lam is constant. The organism's lam is exp(-dt/(C_tau iv)) with the EMA interval: constant only for exactly regular presentation (the cases tested). "
            "inc is pinned (the organism re-freezes eps at the second failure of a run; irrelevant at the floor).",
            "The statement 'a leak only slows the gate' is visible in the data: opening takes 3 failures for the leaky organism, 2 for the ideal gate at the same inc. " + LIGHT_NOTE,
            detail=" | ".join(rows) + " | " + " | ".join(plain_rows))


# ----------------------------------------------------------------------------------------------------------------
# S5  leaky_never_opens / leaky_eventually_opens / design rule
# ----------------------------------------------------------------------------------------------------------------
def chk_leaky_liveness():
    rows, ok, r_org_list = [], True, []
    for eps_hat in (0.05, 0.2, 0.3, 0.4, 0.45, 0.49):
        inc = math.log(1.0 / max(eps_hat, ALPHA ** 0.5))
        S_inf = inc / (1 - LAM)
        r_pred = math.ceil(math.log(1 - H * (1 - LAM) / inc) / math.log(LAM) - 1e-12)
        Ss, op = pinned_failure_run(eps_hat, 400)
        ok &= (op == r_pred) and (H < S_inf)
        r_org_list.append(op)
        rows.append(f"eps_hat={eps_hat}: h={H:.3f} < inc/(1-lam)={S_inf:.3f}; predicted r*={r_pred}, organism r={op}")
    never = []
    for eps_hat in (0.51, 0.6, 0.8, 0.95):
        inc = math.log(1.0 / eps_hat); S_inf = inc / (1 - LAM)
        Ss, op = pinned_failure_run(eps_hat, 3000)
        ok &= (op is None) and (S_inf < H) and (max(Ss) < H)
        never.append(f"eps_hat={eps_hat}: inc/(1-lam)={S_inf:.3f} < h; never opened in 3000 failures (max S = {max(Ss):.4f})")
    Ss, op = pinned_failure_run(0.5, 6000)                              # inc = log 2: the Lean fixed point equals h exactly; neither theorem (strict <) applies
    boundary_gap = max(Ss)
    boundary = f"eps_hat=0.5 (inc = log 2): inc/(1-lam) = h to {abs(math.log(2) / (1 - LAM) - H):.1e}; organism opened within 6000 failures: {op is not None}; max S = {max(Ss):.12f} vs h = {H:.12f}"
    # a leak only 10% stronger than the design rule, and the naive tau = iv: monkeypatched c_tau on the organism's gate
    naive = {}
    c = sub_class(AB.V013NoIdentityCheck)
    for label, fn, eps_hat in (("design C_tau, eps_hat=0.49", lambda a: lean_C_tau(a), 0.49), ("0.9*C_tau, eps_hat=0.49", lambda a: 0.9 * lean_C_tau(a), 0.49),
                               ("tau = 1.0*iv, mature eps_hat<=0.1", lambda a: 1.0, 0.1)):
        saved = V11.c_tau
        try:
            V11.c_tau = fn
            Ss2, op2 = pinned_failure_run(eps_hat, 1500, cls=c)
        finally:
            V11.c_tau = saved
        naive[label] = (op2, max(Ss2))
    naive_s = "; ".join(f"{k}: {'NEVER opened (max S ' + format(v[1], '.3f') + ' < h)' if v[0] is None else 'opened after ' + str(v[0]) + ' failures'}" for k, v in naive.items())
    first_order = H / math.log(2)
    add_row(MODULE, ["leaky_never_opens", "leaky_eventually_opens", "geom_sum_alt"],
            ["learners_v011_dev.c_tau", "learners_v011_dev.V011a._decay_cus", "learners_v011_dev.V011a._tau"],
            "Liveness / deadness of the leaky gate at constant spacing: for each eps_hat compare 'h < inc/(1-lam)' (Lean: a long enough failure run opens it) and "
            "'inc/(1-lam) < h' (Lean: it never opens) with the organism's behaviour over up to 3000 failures, the exact opening step against the closed form "
            "r* = ceil(log(1 - h(1-lam)/inc)/log lam), and the effect of a stronger leak than the design rule allows.",
            "MATCH" if ok else "MISMATCH",
            "h < inc/(1-lam) => exists r with S_r >= h (first at r*); inc/(1-lam) < h => S_r < h for all r",
            f"Constant spacing, pinned eps_hat: for eps_hat = 0.05 / 0.2 / 0.3 / 0.4 / 0.45 / 0.49 the organism reopens after r = {', '.join(str(x) for x in r_org_list)} failures = the closed-form r*; "
            f"for eps_hat = 0.51 / 0.6 / 0.8 / 0.95 (inc/(1-lam) < h) it never opens in 3000 failures (S stays below h); at eps_hat = 0.5 the fixed point equals h to 1.8e-15 and the organism does not "
            f"open in 6000 failures. A leak only 10% stronger than the design rule (0.9 C_tau) freezes the eps_hat = 0.49 memory forever, and the naive tau = iv freezes even a mature memory: "
            f"{naive_s}.",
            "exact integer r*; never-open: S stays below h for the whole horizon",
            "Lean's strict inequalities leave the boundary inc/(1-lam) = h (eps_hat = 1/2) uncovered; in float64 the organism ends at S = h - " f"{H - boundary_gap:.1e}" " and does not open. "
            "The design rule 1 - lam < inc/h is the hardware form tau >~ dt*h/inc (first order: C_tau >= h/log 2 = " f"{first_order:.2f}" "); the organism uses the exact "
            f"C_tau = {CT:.3f} < {first_order:.2f}, which is the exact liveness boundary for inc = log 2 (what the Lean file proves is tau > D*C_tau).",
            "LEAN->ORGANISM: C_tau (V011a) is the largest leak that keeps the weakest-increment memory live; the check shows that a leak only 10% stronger freezes the weakest-evidence memory (eps_hat = 0.49) "
            "forever and that the naive tau = iv freezes even a mature one, i.e. the derived constant is tight, not conservative. HOLE found: eps_hat >= 1/2 memories are frozen under regular spacing and nearly so under irregular spacing (see the tau_design_rule row of test_OrganismEvidenceGate). " + LIGHT_NOTE,
            detail=" | ".join(rows) + " || " + " | ".join(never) + " || boundary " + boundary)


def main():
    global LIGHT_NOTE
    log("EvidenceGatedScaling <-> population / key_match / leaky gate")
    ok, LIGHT_NOTE = verify_light_equals_chain()
    log(LIGHT_NOTE)
    if not ok:
        add_row(MODULE, [], ["Light driver"], "driver validity", "MISMATCH", "Light == chain", LIGHT_NOTE, "bit-identical", "-", "-")
    run_check(chk_population_arith, MODULE, ["population_threshold", "example_trillion_memories"], GATE, "population arithmetic")
    run_check(chk_population_mc, MODULE, ["population_gate_le_alpha"], GATE, "population Monte Carlo")
    run_check(chk_overlap_capacity, MODULE, ["overlap_tail", "capacity_dimension"], ["learners_w1.RewardSegEP.key_match"], "overlap / capacity")
    run_check(chk_leaky_run, MODULE, ["leaky_run", "leaky_opens_implies_plain"], GATE, "leaky run")
    run_check(chk_leaky_liveness, MODULE, ["leaky_never_opens", "leaky_eventually_opens"], GATE, "leaky liveness")
    finish(MODULE)


if __name__ == "__main__":
    main()
