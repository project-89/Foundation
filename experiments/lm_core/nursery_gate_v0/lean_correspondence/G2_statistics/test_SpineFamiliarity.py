#!/usr/bin/env python3
"""Lean <-> organism correspondence check for Foundation/Rung0_Substrate/SpineFamiliarity.lean.

Lean claims: for one register oscillator (unit phasor v) bonded with weights w_b and phases to a clamped presentation z_b,
  E(v) = -sum_b w_b Re(z_b conj v)  >=  -||sum_b w_b z_b||            (registerEnergy_ge)
  E(Z/||Z||) = -||Z||                                                   (registerEnergy_locked)
  so  -||Z||  is the LEAST register energy: the organism's match statistic ||sum w e^{i alpha}|| is minus the ground-state
  coupling energy (familiarity_is_min_energy);  Re(e^{i a} conj e^{i t}) = cos(a - t);  spine A_H on a STAR with symmetric
  couplings w_b/2 equals -sum w_b cos(alpha_b - theta) (star_energy_eq_register);  Growth.localSpawnEnergy is the same star
  (localSpawnEnergy_eq_star).

Organism code exercised (imported, not re-implemented):
  learners_w1.RewardSegEP.key_match         the register FAMILIAR READ statistic (mean over register units of |K_h.u|/(|K_h||u|))
  learners_w1.RewardSegEP.crm_key           the key writer (running mean of e^{i theta_h} conj(u) from a settled free state)
  learners_v011_dev/V010 engage + learners_v010_dev.langevin (gated)   the engaged register settle used by V010.respond
  organism_w1.v05.energy                    the body's own energy function H(w) (v05/organism.py), used to minimise over theta
  learners_w1.RewardSegEP.StructuralGrowthV09._spawn (learners_v09)    the organism's growth operation (for the NOT_IMPLEMENTED row)
Keys are formed by the organism itself (6 W1 cues, 4 presentations each: engage -> settle -> crm_key) so the couplings are
real learned keys, not synthetic.  Probes are W1 presentations (von Mises kappa=4, 5/16 masked).

Run:  .venv/bin/python test_SpineFamiliarity.py     (deterministic, ~15 s)
Exit 0 whenever the run completes (verdicts are compared against expected_verdicts.json by ../run_all.py), nonzero on a crash.  Last stdout line is a one-line JSON summary.
"""
import os, sys, json, math, time, inspect
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
sys.dont_write_bytecode = True
import pathlib  # noqa: E402
SNAP = os.environ.get("NURSERY_SNAPSHOT") or str(pathlib.Path(__file__).resolve().parents[2])   # <repo>/experiments/lm_core/nursery_gate_v0 (this suite lives in <nursery>/lean_correspondence/<group>/)
OUT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(SNAP, "v09"))          # same pattern as v09/gate_v013.py and v09/probe_*.py
import numpy as np  # noqa: E402
import gate_v013 as G13  # noqa: E402  (registered v0.13 harness: build() returns the exact candidate organism + learner)
import organism_w1 as ow  # noqa: E402
import learners_v010_dev as V  # noqa: E402
import learners_v09 as L09  # noqa: E402
from learners_2s import organ_off  # noqa: E402
from learners_w1 import STEPS  # noqa: E402
from world1 import make_bandit_world  # noqa: E402
from scipy.optimize import minimize_scalar  # noqa: E402

MODULE = "SpineFamiliarity"
TEST_FILE = "test_SpineFamiliarity.py"
ROWS = []
SEED = 101


_SYMBOL_FILES = [("organism_w1.v05.energy", "v05/organism.py:energy"), ("organism_w1", "w1/organism_w1.py"),
                 ("learners_v010_dev", "v09/learners_v010_dev.py"), ("learners_v011_dev", "v09/learners_v011_dev.py"),
                 ("learners_v012_dev", "v09/learners_v012_dev.py"), ("learners_v013_dev", "v09/learners_v013_dev.py"),
                 ("learners_v093_dev", "v09/learners_v093_dev.py"), ("learners_v091", "v09/learners_v091.py"),
                 ("learners_v092", "v09/learners_v092.py"), ("learners_v09", "v09/learners_v09.py"),
                 ("learners_v08", "v08/learners_v08.py"), ("learners_w1", "w1/learners_w1.py"), ("learners_2s", "two_system/learners_2s.py"),
                 ("world1", "world1.py"), ("gate_v013", "v09/gate_v013.py"), ("v05.organism", "v05/organism.py")]


def _sym(sym):
    """Render 'module.Class.method (note)' as 'dir/file.py:Class.method (note)' (paths relative to experiments/lm_core/nursery_gate_v0/)."""
    for mod, path in _SYMBOL_FILES:
        if sym == mod or sym.startswith(mod + ".") or sym.startswith(mod + " "):
            rest = sym[len(mod):]
            if mod == "organism_w1.v05.energy":
                return path + rest
            return path + (":" + rest[1:] if rest.startswith(".") else rest)
    return sym


def add(**kw):
    kw.setdefault("lean_module", MODULE)
    kw.setdefault("test_file", TEST_FILE)
    kw["organism_symbols"] = [_sym(x) for x in kw["organism_symbols"]]
    ROWS.append(kw)
    return kw


def coupling_energy(org, W):
    """The body's own energy (v05.energy) restricted to the coupling term: Landau (mu, g, s) and inhibition (lam) set to 0,
    so what is evaluated is H = -1/2 Re sum_kj C_kj conj(w_k) w_j, the A_H cosine energy of the bonds."""
    N = org.N
    z = np.zeros(N)
    return ow.v05.energy(W, org.C, z, z, z, 0.0, org.body.module_index(), org.body.modules)


def state_with(org, u, h, th, amp_P=None, amp_h=1.0):
    """Batch of states: P units = clamped presentation u (times amp_P), register unit h = amp_h e^{i th}, everything else 0."""
    th = np.atleast_1d(th)
    W = np.zeros((len(th), org.N), complex)
    W[:, 0:16] = u[None, :] if amp_P is None else (u * amp_P)[None, :]
    W[:, h] = amp_h * np.exp(1j * th)
    return W


def minimise_over_theta(org, u, h, **kw):
    f = lambda t: float(coupling_energy(org, state_with(org, u, h, t, **kw))[0])
    grid = np.linspace(-np.pi, np.pi, 2049)
    E = coupling_energy(org, state_with(org, u, h, grid, **kw))
    i = int(E.argmin())
    r = minimize_scalar(f, bounds=(grid[max(i - 1, 0)], grid[min(i + 1, len(grid) - 1)]), method="bounded",
                        options={"xatol": 1e-13})
    return float(r.fun), float(r.x), float(E.min()), E


def circ(a, b):
    return float(np.angle(np.exp(1j * (a - b))))


def build_keys():
    """The organism forms the keys: register i <- W1 cue i (i = 0..5), 4 presentations each."""
    org, lr = G13.build(G13.CAND, "native", SEED, 80)
    world = make_bandit_world(SEED)
    rng = np.random.default_rng([SEED, 1])
    regs = lr._regs(org)
    B = lr.reps
    for ci, cue_id in enumerate(world.cues("A")):
        for _ in range(4):
            cue, mask = world.present(cue_id, rng, 1)
            cue_b, mask_b = np.repeat(cue, B, 0), np.repeat(mask, B, 0)
            mu = np.asarray(lr.engage(org, regs, ci))
            free, _ = ow.langevin(ow.init_state(rng, B, org.N), org, rng, STEPS, cue_b, mask_b, mu_extra=mu)
            lr.crm_key(org, free, regs[ci], ci)
    return org, lr, world, regs


# ------------------------------------------------------------------------------------------------------------------
def check_min_energy(org, lr, world, regs):
    rng = np.random.default_rng([SEED, 2])
    worst_E = worst_phase = worst_km = worst_floor = worst_sum_proj = 0.0
    worst_amp_E = worst_amp_phase = 0.0
    n = 0
    cues = world.cues("A")
    for ci, cue_id in enumerate(cues):
        probes = []
        noisy, mask = world.present(cue_id, rng, 8)
        probes += [(noisy[i:i + 1], mask[i:i + 1]) for i in range(8)]                       # own cue, masked
        noisy, mask = world.present(cue_id, rng, 1)
        probes.append((noisy, np.ones_like(mask)))                                          # own cue, fully observed
        other = cues[(ci + 3) % len(cues)]
        noisy, mask = world.present(other, rng, 4)
        probes += [(noisy[i:i + 1], mask[i:i + 1]) for i in range(4)]                       # other cue
        for cue, mask in probes:
            u = np.where(mask[0], np.exp(1j * cue[0]), 0.0)
            km = lr.key_match(org, cue, mask, regs[ci])                                     # the organism's familiar-read statistic
            stat = []
            for h in regs[ci]:
                K = org.C[h, 0:16]
                Z = K @ u                                                                   # sum_b w_b z_b with w_b = |K_hb|, z_b = (K_hb/|K_hb|) u_b
                fmin, th_min, gmin, Egrid = minimise_over_theta(org, u, h)
                worst_E = max(worst_E, abs(fmin + abs(Z)))                                   # E_min = -||Z||
                worst_floor = max(worst_floor, float(np.max(-abs(Z) - Egrid)))               # E(v) >= -||Z|| on the whole grid
                worst_phase = max(worst_phase, abs(circ(th_min, np.angle(Z))))              # minimiser = locked phase arg Z
                # sum_proj_eq: sum_b w_b Re(z_b conj v) == Re((sum w z) conj v)
                v = np.exp(1j * 0.7)
                lhs = float(np.sum(np.abs(K) * np.real((K / np.maximum(np.abs(K), 1e-300)) * u * np.conj(v))))
                rhs = float(np.real((K @ u) * np.conj(v)))
                worst_sum_proj = max(worst_sum_proj, abs(lhs - rhs))
                stat.append(-fmin / (np.linalg.norm(K) * np.linalg.norm(u) + 1e-12))
                # Stuart-Landau amplitudes: weights absorb them (w_b := |K_hb| a_b); energy scales with the register amplitude
                aP = rng.uniform(0.5, 5.0, size=16); ah = float(rng.uniform(0.3, 2.0))
                fmin2, th2, _, _ = minimise_over_theta(org, u, h, amp_P=aP, amp_h=ah)
                Z2 = K @ (u * aP)
                worst_amp_E = max(worst_amp_E, abs(fmin2 + ah * abs(Z2)))
                worst_amp_phase = max(worst_amp_phase, abs(circ(th2, np.angle(Z2))))
                n += 1
            worst_km = max(worst_km, abs(km - float(np.mean(stat))))
    tol, tol_phase = 1e-9, 1e-6
    # discrimination control: the bound -sum_b w_b |u_b| (ignoring the key phases) is NOT the minimum; the test must see the gap
    gap = []
    for ci in range(len(cues)):
        noisy, mask = world.present(cues[ci], rng, 1)
        u = np.where(mask[0], np.exp(1j * noisy[0]), 0.0)
        for h in regs[ci]:
            K = org.C[h, 0:16]
            gap.append(float(np.sum(np.abs(K) * np.abs(u)) - abs(K @ u)))
    ok = (max(worst_E, worst_floor, worst_km, worst_sum_proj, worst_amp_E) < tol and max(worst_phase, worst_amp_phase) < tol_phase
          and min(gap) > 1e-3)
    add(lean_decls=["registerEnergy_ge", "registerEnergy_locked", "familiarity_is_min_energy", "sum_proj_eq"],
        organism_symbols=["learners_w1.RewardSegEP.key_match", "learners_w1.RewardSegEP.crm_key",
                          "organism_w1.v05.energy (body energy H(w))", "learners_v010_dev.V010.respond (register familiar read uses key_match)"],
        check=(f"{n} (register unit x W1 probe) cases on organism-learned keys: numerically minimise the BODY's own coupling energy over the register "
               "phase theta (2049-point grid + bounded Brent to 1e-13) and compare with -||sum_b K_hb u_b||; compare key_match with the mean over the "
               "register's units of (-E_min)/(|K_h||u|); check E >= -||Z|| on the whole grid, argmin theta = arg Z, and the same at random Stuart-Landau "
               "amplitudes (P in [0.5,5], register in [0.3,2])."),
        verdict="MATCH" if ok else "MISMATCH",
        lean_prediction="min_theta E_h(theta) = -||sum_b K_hb u_b||, attained at arg Z; key_match = mean_h ||Z_h||/(|K_h||u|) = -E_min/(|K_h||u|)",
        organism_output=(f"max|E_min+||Z|||={worst_E:.2e}; max violation of E>=-||Z|| on grid={worst_floor:.2e}; max |argmin-arg Z|={worst_phase:.2e} rad; "
                         f"max|key_match - mean_h(-E_min/(|K||u|))|={worst_km:.2e}; sum_proj_eq {worst_sum_proj:.1e}; at Stuart-Landau amplitudes: "
                         f"max|E_min+a_h||Z_w|||={worst_amp_E:.2e}, phase {worst_amp_phase:.2e}; discrimination control: the phase-blind value "
                         f"sum_b|K_hb||u_b| exceeds ||Z|| by >= {min(gap):.3f} (so agreement is not trivial)"),
        tolerance="energies/key_match 1e-9 (quadratic well: energy error ~ delta_theta^2; key_match carries +1e-12 in its denominator); argmin PHASE 1e-6 rad "
                  "(a value-based minimiser resolves theta only to ~sqrt(eps*|E|/|Z|) ~ 3e-8 rad)",
        hypothesis_gaps="Lean: ONE register oscillator, deterministic energy, no noise/settle. Organism: a register is a MODULE of 2 hidden units and key_match averages "
                        "the per-unit statistic (each unit satisfies the Lean statement; the two units are uncoupled inside the key-forming phase but write() may add "
                        "intra-register bonds, which this check does not exercise). Stuart-Landau amplitudes are NOT unit (P ~4.7 clamped / ~1.3 free, hidden ~0.6-1.6): "
                        "the Lean weights w_b absorb the clamped amplitudes, so the statement survives (checked), but the Lean's 'unit amplitude' reading of the "
                        "statistic changes by the amplitude factor. OUTSIDE THE HYPOTHESES (non-unit amplitudes, 2-unit register, masked probes) the check still passes to 1e-9.",
        notes="The statistic the organism thresholds (theta_new=0.5, theta_protect=0.7, the V010z familiar read) is exactly minus the ground-state coupling energy of a "
              "register unit, normalised by |K_h||u|. Digital in the organism (key_match reads C), physical in the Lean. LEAN->ORGANISM: none (a rooting identity after the fact: it "
              "legitimises the statistic as physics but changed no organism code).")
    return ok


def check_star(org, lr, world, regs):
    rng = np.random.default_rng([SEED, 3])
    worst_star = worst_spine = worst_cos = worst_key = 0.0
    for _ in range(200):
        m = int(rng.integers(2, 17))
        w = rng.uniform(0.0, 3.0, size=m)                    # w_b >= 0 (NNReal)
        alpha = rng.uniform(-np.pi, np.pi, size=m)
        theta = float(rng.uniform(-np.pi, np.pi))
        kappa = rng.uniform(-np.pi, np.pi, size=m)           # key phases (gauge): alpha_b = phi_b + kappa_b
        phi = alpha - kappa
        N = 1 + m
        C = np.zeros((N, N), complex)
        C[0, 1:] = w * np.exp(1j * kappa); C[1:, 0] = np.conj(C[0, 1:])               # Hermitian, symmetric magnitudes
        W = np.concatenate([[np.exp(1j * theta)], np.exp(1j * phi)])[None, :]
        z = np.zeros(N)
        E_org = float(ow.v05.energy(W, C, z, z, z, 0.0, np.full(N, -1), 1)[0])        # the body's energy function on the star
        E_lean = -float(np.sum(w * np.cos(alpha - theta)))                             # star_energy_eq_register
        # independent spine A_H: -sum_ij K_ij a_i a_j cos(phi_i - phi_j), K = starCoupling w (w_b/2 each way), leaves at alpha_b
        ph = np.concatenate([[theta], alpha]); K = np.zeros((N, N)); K[0, 1:] = w / 2; K[1:, 0] = w / 2
        E_spine = -float(np.sum(K * np.cos(ph[:, None] - ph[None, :])))
        worst_star = max(worst_star, abs(E_org - E_lean)); worst_spine = max(worst_spine, abs(E_spine - E_lean))
        a, t = rng.uniform(-9, 9, size=2)
        worst_cos = max(worst_cos, abs(float(np.real(np.exp(1j * a) * np.conj(np.exp(1j * t)))) - math.cos(a - t)))   # re_phasor_eq_cos
    # the same identity on REAL learned keys of the organism (observed sites only)
    for ci, cue_id in enumerate(world.cues("A")):
        noisy, mask = world.present(cue_id, rng, 1)
        u = np.where(mask[0], np.exp(1j * noisy[0]), 0.0)
        for h in regs[ci]:
            K = org.C[h, 0:16]
            for th in np.linspace(-np.pi, np.pi, 13):
                E_org = float(coupling_energy(org, state_with(org, u, h, th))[0])
                obs = mask[0]
                E_lean = -float(np.sum(np.abs(K[obs]) * np.cos(np.angle(K[obs]) + noisy[0][obs] - th)))     # alpha_b = cue phase - key phase
                worst_key = max(worst_key, abs(E_org - E_lean))
    tol = 1e-12
    ok = max(worst_star, worst_spine, worst_cos, worst_key) < 1e-11
    add(lean_decls=["star_energy_eq_register", "re_phasor_eq_cos"],
        organism_symbols=["organism_w1.v05.energy (A_H cosine energy of the bonds)", "v05.organism.build_structure (Hermitian complex C)"],
        check="200 random stars (2-16 leaves, random w>=0, alpha, theta, key-phase gauge) and 6x2x13 learned-key states: the body's energy() equals "
              "-sum_b w_b cos(alpha_b - theta), also equals an independent spine A_H -sum_ij K_ij cos(phi_i-phi_j) with K = w/2 each way; Re(e^{ia} conj e^{it}) = cos(a-t).",
        verdict="MATCH" if ok else "MISMATCH",
        lean_prediction="energy(starCoupling w, starState theta alpha) = -sum_b w_b cos(alpha_b - theta), alpha_b = cue phase - key phase",
        organism_output=f"max|E_body - E_Lean|={worst_star:.1e}; max|E_spine - E_Lean|={worst_spine:.1e}; re_phasor_eq_cos {worst_cos:.1e}; learned keys {worst_key:.1e}",
        tolerance="1e-11 absolute (float64 sums of <= 16 cosines)",
        hypothesis_gaps="Organism couplings are complex Hermitian with |C_hb| = w_b (runtime convention); the Lean K = |C|/2 per direction (the factor-2 "
                        "convention of EngineRuntimeBridge), and the key PHASE kappa_b is the gauge that turns the Lean's real star into the organism's complex "
                        "one. P-P and H-H bonds are zero for these states (build_structure touches only H bonds). OUTSIDE the star (a full body state with P-P/H-H/L bonds and "
                        "Landau terms) the identity is not claimed; the register read only uses the star part.",
        notes="The organism's body energy and the Lean spine energy are the same function on the register star: a rooting identity verified by "
              "evaluating the organism's own energy().")
    return ok


def check_settle(org, lr, world, regs):
    """Beyond the Lean statement (its SCOPE excludes convergence): does the organism's own engaged register settle reach the locked phase?"""
    rng = np.random.default_rng([SEED, 4])
    B = 64
    rows = []
    worst = 0.0
    minR = 1.0
    for full in (True, False):
        for ci, cue_id in enumerate(world.cues("A")):
            noisy, mask = world.present(cue_id, rng, 1)
            if full:
                mask = np.ones_like(mask)
            cue_b, mask_b = np.repeat(noisy, B, 0), np.repeat(mask, B, 0)
            with organ_off(org):                                             # exactly the register familiar read (V010.respond)
                fin, _ = V.langevin(ow.init_state(rng, B, org.N), org, rng, org.phys.query_steps, cue_b, mask_b, mu_extra=lr.engage(org, regs, ci))
            u = np.where(mask[0], np.exp(1j * noisy[0]), 0.0)
            for h in regs[ci]:
                Z = org.C[h, 0:16] @ u
                zbar = np.exp(1j * np.angle(fin[:, h])).mean()
                d = abs(circ(np.angle(zbar), np.angle(Z)))
                worst = max(worst, d); minR = min(minR, float(abs(zbar)))
                rows.append((bool(full), ci, int(h), round(d, 4), round(float(abs(zbar)), 4)))
    full_worst = max(r[3] for r in rows if r[0]); masked_worst = max(r[3] for r in rows if not r[0])
    gated = bool(getattr(V.langevin, "_is_gated", False)) and getattr(lr.engage(org, regs, 0), "gate_units", None) is not None
    ok = worst < 0.1 and minR > 0.95 and gated
    add(lean_decls=["familiarity_is_min_energy"],
        organism_symbols=["learners_v010_dev.langevin (gated engaged settle)", "learners_2s.organ_off", "learners_v011_dev.V011d.engage",
                          "organism_w1.langevin"],
        check="the organism's own engaged register read (organ off, other registers disconnected+quenched, 800 steps, 64 independent settles) on the learned "
              "keys: circular-mean phase of each register unit vs arg(K_h . u) (the Lean's locked phase), for 6 fully observed and 6 masked probes.",
        verdict="MATCH" if ok else "PARTIAL",
        lean_prediction="the register unit relaxes to v = Z/||Z|| (the energy minimiser); Lean SCOPE: convergence itself is Kuramoto/LaSalle, NOT proven in this file",
        organism_output=f"max |circ mean - arg Z|: fully observed {full_worst:.3f} rad, masked {masked_worst:.3f} rad (24 unit-settles each); min phase concentration R={minR:.3f}; gated-engagement wrapper active on learners_v010_dev.langevin: {gated}",
        tolerance="0.1 rad (settle noise T=0.05 over 800 steps; unobserved P sites free-run at amplitude ~1.3 and add a small aligned drive)",
        hypothesis_gaps="Beyond the theorem. In the settle the unobserved sensory units are NOT absent: mu_io = 1 so they oscillate (amp ~1.3) with free phases that align "
                        "to the register, adding drive the clamped-only energy does not contain; the masked offset (" + f"{masked_worst:.3f} rad vs {full_worst:.3f} rad fully observed" + ") is that effect.",
        notes="The dynamics realise the landscape: with 64/64 settles agreeing (R>0.95) the register unit sits on the Lean minimiser. This is physical evidence "
              "for the 'familiarity is minimal coupling energy' reading; the organism nevertheless thresholds the digital key_match, not the settled amplitude/energy.")
    return ok


def check_spawn():
    src = inspect.getsource(L09.StructuralGrowthV09._spawn)
    random_bonds = "standard_normal" in src
    hits = 0
    for root, _, files in os.walk(SNAP):
        if "artifacts" in root.split(os.sep) or "lean_correspondence" in root.split(os.sep):
            continue                                  # this suite's own sources (they quote the searched words) are not organism code
        for f in files:
            if f.endswith(".py"):
                try:
                    t = open(os.path.join(root, f)).read()
                except Exception:
                    continue
                hits += ("localSpawn" in t) + ("consensus" in t.lower())
    add(lean_decls=["localSpawnEnergy_eq_star"],
        organism_symbols=["learners_v09.StructuralGrowthV09._spawn", "learners_v09.TwoSystemV09.address (grow=True activates a dormant register)"],
        check="static: does any nursery code place a NEW oscillator at the minimum of localSpawnEnergy (arg of the weighted neighbour phasor sum)?",
        verdict="NOT_IMPLEMENTED",
        lean_prediction="a spawned node bonded to sites theta_j with weights K_j>=0 has local energy -sum K_j cos(x - theta_j) = star A_H; the engine places it at the consensus phase x*",
        organism_output=f"StructuralGrowthV09._spawn draws Hermitian Gaussian bonds from a dedicated stream (standard_normal in source: {random_bonds}); no occurrence of "
                        f"localSpawn/consensus placement in nursery python sources (hits={hits})",
        tolerance="n/a",
        hypothesis_gaps="The Lean Growth module models the lattice ENGINE's growth.rs (spawn at neighbour consensus), a different code base from the nursery organism.",
        notes="The ENERGY identity (localSpawnEnergy = star energy) is exercised by the star row above with the organism's energy(); what is missing is the spawn "
              "OPERATION in the nursery. A register hidden unit does reach its consensus phase dynamically (settle row), so a consensus-placed spawn would be "
              "a free initialisation (init at arg of K . u) rather than a new law. NOT claimed to improve G2/R4; open design option only.")
    return True


def main():
    t0 = time.time()
    org, lr, world, regs = build_keys()
    ok = True
    for fn in (check_min_energy, check_star, check_settle):
        ok &= bool(fn(org, lr, world, regs))
    check_spawn()
    verdicts = [r["verdict"] for r in ROWS]
    worst = "MISMATCH" if "MISMATCH" in verdicts else ("PARTIAL" if "PARTIAL" in verdicts else "MATCH")
    json.dump(ROWS, open(os.path.join(OUT, "rows_SpineFamiliarity.json"), "w"), indent=1)
    summary = {"module": MODULE, "verdict": worst, "rows": [{"decls": r["lean_decls"], "verdict": r["verdict"]} for r in ROWS],
               "secs": round(time.time() - t0, 1)}
    print(json.dumps(summary, separators=(",", ":")))
    sys.exit(0)


if __name__ == "__main__":
    main()
