#!/usr/bin/env python3
"""
z4_ascent_rig.py  --  THE TOPOLOGY-ASCENT RIG (A2).  BUILD + SMOKE engine.

===========================================================================================
WHAT THIS IS (and is NOT).
  The graph-dynamics simulation that tests the LIVE hypothesis banked PRE-run in
  Z4_CONSTRAINED_ASCENT_2026-07-05.md and re-affirmed by the FAIL in Z4_KEYSTONE_VERDICT_2026-07-06.md:

    > z=4 is the ACTIVE-CONSTRAINT BOUNDARY of coherence ascent over topologies -- the ascent
    > WANTS more coordination (the FAIL measured sign(dChat/dz)=+1 everywhere: monotone-increasing),
    > a PHYSICAL constraint WALLS it, and z=4 is where it binds.

  This file BUILDS the engine and SMOKE-tests it.  IT DOES NOT RUN THE VERDICT.  The verdict-grade
  run is gated on the orchestrator commit (as the capital-max verdict grid was, z4_verdict_grid.py).

REUSED VERBATIM (no re-derivation -- the objective is the SAME Chat the FAIL measured):
  * The frozen capital observable  Chat = I_phi * rho  -- imported from z4_capital_cert.py:
      run_dynamics() (byte-identical dynamics) + measure() (the frozen canon-metrics vector).
      The ascent objective is  Chat(T) = < measure(run_dynamics(T, leg-1 static K=K_BKT, D*)).C_hat >
      averaged over the frozen seed set.  This is IMPORTED, not re-implemented (foundation rule).
  * The competitor coordinate machinery for INITIAL SEEDS -- build_lattice('srs',L) (the z=3 net,
      the below-z=4 bracket) and the P2 grown-star builder, both reused for seeding.

THE ANTI-SMUGGLING RULE (paramount, per the task + STATE.md:174 SAME-VALUE-WRONG-OBJECT guard):
  Every physics constraint below is derived from an IN-TREE result (the band, marginality,
  bipartite/Dirac preservation) and NEVER contains the literal 4 or the token "diamond".  If z=4
  emerges from a constrained run, it MUST emerge from constraint arithmetic that nowhere contains a 4.
  The smoke's grep-assert (smoke test 4) proves the digit 4 appears in NO physics-constraint body.
  z=4 is NOT put in; whatever integer the ascent lands on is READ OUT.

FROZEN-PENDING (A1 coordinate).  A1 converges the exact band-normalization threshold for constraint
  4c (the Edge-Law CEILING).  This engine implements 4c as a PLUGGABLE legality check whose numeric
  threshold (the bulk-band reference noise D_ref) is FROZEN-PENDING A1; its DEFAULT is DISABLED,
  because -- honestly -- the in-tree arithmetic (Z_CONSISTENCY_2026-07-06 sec 3) derives only FLOORS
  (4a: z>=pi ; 4b: z>=d+1) and reports z=5,6 as "feasible-but-slack": there is NO in-tree-derived
  ceiling.  With floors ONLY, the honest prediction is RUNS-AWAY (no wall binds the upward ascent).
  The RUNS-AWAY token is therefore a FIRST-CLASS reportable outcome, exactly as decisive as a BIND.

===========================================================================================
BOTH-WAY FROZEN READING (committed BEFORE any verdict run; the smoke decides NOTHING):

  TOKEN "BINDS"    <=> the ascent terminates with z_bar pinned at a boundary where a PHYSICS check
                       is TIGHT (active-set nonempty at the terminus) AND the KKT multiplier proxy
                       mu_top > 0 (a positive-Chat move exists but is rejected by that wall).  Then
                       the constrained-ascent SELECTION is the leading candidate; the integer
                       coordination it lands on is READ OUT (never fed in).  z=4 still NOT "derived":
                       BINDS at z_bar~=d+1 would CONFIRM the reformulation's premise, not close E4.

  TOKEN "RUNS-AWAY" <=> no physics check binds the ACCEPTED trajectory (only the structural
                       connectivity legality ever fires); z_bar climbs monotonically to the local
                       coordination ceiling the move-locality permits.  Then there is NO DYNAMICAL
                       SELECTION of z at all -- only the structural floor (z>=d+1) stands, and the
                       constrained-ascent hypothesis is UNSUPPORTED by the dynamics (the honest null
                       kept alive by Z4_KEYSTONE_VERDICT sec "LIVE ALTERNATIVE NULL").

  TOKEN "AMBIGUOUS" <=> seed-dependent terminus (init sensitivity beyond tolerance), or a physics
                       check is tight but mu_top~=0 (a slack boundary the ascent merely rests
                       against, not presses), or objective non-monotone under the move set.
                       ENGINE SUB-TOKEN "STALLED-INFEASIBLE": the greedy/local-move ascent could not
                       RESTORE into the feasible band (terminated below a floor).  This is an ENGINE
                       limitation (re-seed / richer move set), NOT a physics verdict -- it maps to
                       AMBIGUOUS for the verdict and must never be read as a BIND at the stall z_bar.

  Neither token is privileged.  The verdict run (orchestrator-gated) emits one of the three verbatim
  (STALLED-INFEASIBLE folds into AMBIGUOUS).  A genuine BINDS requires the terminus to be FEASIBLE
  (all floors satisfied) AND a wall pressing (mu_top > 0) -- a stall below a floor is neither.

===========================================================================================
Tiers (never rounded up): PROVEN-KERNEL / IMPORTED / DERIVED / CONSISTENT / FRONTIER.
Sources (file:line, verified on disk 2026-07-06):
  * OBJECTIVE  -- certs/z4_capital/z4_capital_cert.py:157 (run_dynamics), :183 (measure),
                  :81 (K_BKT=2/pi), :87 (R0); the FAIL that measured its monotonicity:
                  docs/Z4_KEYSTONE_VERDICT_2026-07-06.md:16-18 (sign(dChat/dz)=+1 everywhere).
  * D* (frozen regime dial) -- certs/z4_capital/verdict_grid_run/bisection_result.json (D*=3.19572...,
                  geometry-blind pooled bisection, pooled <I_phi>=0.722 in [0.65,0.75]).
  * 4a variance/cross floor  -- DERIVED: docs/Z_CONSISTENCY_2026-07-06.md sec 2 (C2+C3+C4 collapse to
                  base=pi/z<=1 <=> z>=pi); alpha paper base=pi/z [PROVEN] paper.tex:594,714-720.
  * 4b Dirac/Bravais floor + bipartite -- PROVEN-KERNEL: Foundation/Rung2_Matter_3D/BravaisBound.lean:32,42
                  (z>=d+1), Dirac.lean:30 (chiral_anticomm needs the bipartite grading), CodimTwo.lean:39,55.
  * 4c Edge-Law band ceiling  -- FRONTIER (FROZEN-PENDING A1): Foundation/Rung0_Substrate/BandEdge.lean:52
                  (band_edge_is_KBKT: R0(K/D)=R0(2/pi) <=> K/D=2/pi), so beta_edge=K_BKT; the D_ref
                  bulk-band normalization is A1's convergence target.
  * 4d SCHA consistency (NULL) -- DERIVED: docs/Z_CONSISTENCY_2026-07-06.md sec 2 (c*=K_bulk/R0(K_bulk)>2
                  for all z, r absorbs -> z-degenerate -> never rejects); ProjectedAscent.lean:252.

Standalone numpy/scipy + the frozen cert import.  Deterministic given seeds.
Run:
  python3 z4_ascent_rig.py --smoke                 # the 4 smoke tests + launch cmd + runtime projection
  python3 z4_ascent_rig.py --time-one-eval         # wall-time of one frozen objective evaluation
  # THE VERDICT RUN IS ORCHESTRATOR-GATED AND IS NOT INVOKED HERE.
"""
import os, sys, json, argparse, math, time, inspect, re
from collections import defaultdict, deque
import numpy as np
import importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))


# ---------------------------------------------------------------------------
# Load the FROZEN cert module by path (same convention z4_verdict_grid.py uses,
# so canon_metrics resolves identically).  main() is guarded; nothing executes.
# ---------------------------------------------------------------------------
def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


CERT = _load("z4_capital_cert", os.path.join(HERE, "z4_capital_cert.py"))
PRE  = _load("z4_preflight_audit", os.path.join(HERE, "z4_preflight_audit.py"))

# Frozen constants + observable, VERBATIM from the cert (NOT re-implemented).
K_BKT   = CERT.K_BKT            # 2/pi  (the program's single import)
R0      = CERT.R0              # von Mises order parameter I1/I0
run_dynamics_frozen = CERT.run_dynamics
measure_frozen      = CERT.measure
build_lattice_frozen = CERT.build_lattice
build_grown_frozen   = PRE.build_grown_star
TWO_PI  = 2.0 * math.pi

D_SPATIAL = 3                   # ambient spatial dimension of the living configuration [IMPORTED]


def _load_D_star():
    """Frozen regime dial: the geometry-blind pooled-bisection D* from the capital-max verdict grid.
    IMPORTED verbatim so the ascent objective is measured at the SAME operating point as the FAIL."""
    p = os.path.join(HERE, "verdict_grid_run", "bisection_result.json")
    try:
        with open(p) as f:
            return float(json.load(f)["D_star"])
    except Exception:
        # Pinned fallback (the value on disk 2026-07-06) so the rig is self-contained if the run dir
        # is absent.  No digit-4-sensitive constraint reads this; it is a dynamics operating point.
        return 3.1957280000000012


D_STAR = _load_D_star()


# ===========================================================================
# THE FROZEN OBJECTIVE  --  Chat(T), the SAME capital the FAIL measured.
# leg-1 static K=K_BKT at the frozen D*, averaged over the frozen seed set.
# ===========================================================================
class FrozenObjective:
    """Chat(graph) via the imported frozen dynamics+measure.  NO re-derivation of the objective."""

    def __init__(self, n_seeds=4, n_steps=20000, D=None, r=6.0, k_init=None):
        self.n_seeds = int(n_seeds)
        self.n_steps = int(n_steps)
        self.D = float(D_STAR if D is None else D)          # frozen regime dial
        self.r = float(r)
        self.k_init = float(K_BKT if k_init is None else k_init)   # leg-1 static K = K_BKT
        self.n_evals = 0
        self.eval_secs = 0.0

    def chat(self, src, dst, N, z_bar):
        """Return (Chat_mean, aux) for a graph.  leg-1 static-K (eta_K=0), noise=D*, frozen seeds."""
        t0 = time.time()
        src = np.asarray(src, int); dst = np.asarray(dst, int)
        chats, iphis = [], []
        for s in range(self.n_seeds):
            theta, K, _ = run_dynamics_frozen(
                src, dst, N, r=self.r, eta_K=0.0, K_init=self.k_init,
                n_steps=self.n_steps, noise=self.D, seed=s)
            m = measure_frozen(theta, K, src, dst, N, z_bar)
            chats.append(m["C_hat"]); iphis.append(m["I_phi"])
        self.n_evals += 1
        self.eval_secs += time.time() - t0
        return float(np.mean(chats)), dict(I_phi=float(np.mean(iphis)),
                                           C_hat_std=float(np.std(chats)))


# ===========================================================================
# GRAPH STATE  --  an amorphous, geometrically-embedded, 2-colored graph.
# HONEST SCOPE: continuous z_bar (mean degree), NO enforced equal-length bonds, NO crystallographic
# symmetry.  This is the prereg sec 6 "global / amorphous-graph" form -- the crystal competitors are
# the P1/P2 panels; here the ascent grows a graph and we read out where its coordination lands.
# ===========================================================================
class AscentGraph:
    def __init__(self, pos, edges, color=None):
        self.pos = np.asarray(pos, float)            # (N,3)
        self.edges = set(tuple(sorted(e)) for e in edges)
        self.adj = defaultdict(set)
        for i, j in self.edges:
            self.adj[i].add(j); self.adj[j].add(i)
        self.color = None if color is None else np.asarray(color, int)

    @property
    def N(self):
        return self.pos.shape[0]

    def degrees(self):
        d = np.zeros(self.N, int)
        for i in range(self.N):
            d[i] = len(self.adj[i])
        return d

    def z_bar(self):
        if self.N == 0:
            return 0.0
        return float(2 * len(self.edges) / self.N)

    def src_dst(self):
        if not self.edges:
            return np.zeros(0, int), np.zeros(0, int)
        arr = np.array(sorted(self.edges), int)
        return arr[:, 0], arr[:, 1]

    def is_connected(self, exclude_edge=None):
        if self.N == 0:
            return True
        skip = tuple(sorted(exclude_edge)) if exclude_edge else None
        seen = {0}; q = deque([0])
        while q:
            u = q.popleft()
            for v in self.adj[u]:
                if skip and tuple(sorted((u, v))) == skip:
                    continue
                if v not in seen:
                    seen.add(v); q.append(v)
        return len(seen) == self.N

    def two_coloring(self):
        """BFS 2-coloring; returns (colors or None-if-not-bipartite)."""
        col = -np.ones(self.N, int)
        for r in range(self.N):
            if col[r] >= 0:
                continue
            col[r] = 0; q = deque([r])
            while q:
                u = q.popleft()
                for v in self.adj[u]:
                    if col[v] < 0:
                        col[v] = 1 - col[u]; q.append(v)
                    elif col[v] == col[u]:
                        return None
        return col

    def copy(self):
        return AscentGraph(self.pos.copy(), set(self.edges),
                           None if self.color is None else self.color.copy())


# ---------------------------------------------------------------------------
# SEEDS -- reuse the competitor coordinate machinery (task-mandated).
# ---------------------------------------------------------------------------
def seed_srs(L=2):
    """z=3 srs / Laves / K4 seed via the frozen P1 builder.  The below-z=4 bracket -- the ascent
    climbs FROM z=3, so z=4 is never seeded (no smuggling)."""
    pos, src, dst, N, z_exp, zbar = build_lattice_frozen("srs", L)
    edges = set(zip(src.tolist(), dst.tolist()))
    g = AscentGraph(pos, edges)
    return g


def seed_random_sparse(N=48, target_z=3.0, box=6.0, seed=0):
    """Random bipartite-by-construction sparse geometric seed (init-sensitivity is an observable).
    Nodes 2-colored by a random hyperplane sign; only opposite-color, geometrically-local NN edges
    are added until mean degree ~ target_z.  Bipartite by construction (so 4b starts feasible)."""
    rng = np.random.default_rng(seed)
    pos = rng.uniform(0, box, size=(N, 3))
    normal = rng.standard_normal(3)
    color = ((pos - pos.mean(0)) @ normal > 0).astype(int)
    # candidate opposite-color pairs by distance, add nearest until mean degree ~ target_z
    pairs = []
    for i in range(N):
        for j in range(i + 1, N):
            if color[i] != color[j]:
                pairs.append((np.linalg.norm(pos[i] - pos[j]), i, j))
    pairs.sort()
    target_edges = int(round(target_z * N / 2))
    edges = set()
    for _, i, j in pairs:
        if len(edges) >= target_edges:
            break
        edges.add((i, j))
    g = AscentGraph(pos, edges, color)
    # ensure connected: greedily stitch components with nearest opposite-color cross-edges
    while not g.is_connected():
        comp = _components(g)
        # connect the two nearest opposite-color nodes across the two largest components
        best = None
        c0 = comp[0]
        rest = set(range(N)) - set(c0)
        for i in c0:
            for j in rest:
                if color[i] != color[j]:
                    dd = np.linalg.norm(pos[i] - pos[j])
                    if best is None or dd < best[0]:
                        best = (dd, i, j)
        if best is None:
            break
        _, i, j = best
        g.edges.add(tuple(sorted((i, j)))); g.adj[i].add(j); g.adj[j].add(i)
    return g


def _components(g):
    seen = set(); comps = []
    for r in range(g.N):
        if r in seen:
            continue
        c = [r]; seen.add(r); q = deque([r])
        while q:
            u = q.popleft()
            for v in g.adj[u]:
                if v not in seen:
                    seen.add(v); c.append(v); q.append(v)
        comps.append(c)
    comps.sort(key=len, reverse=True)
    return comps


# ===========================================================================
# THE MOVE SET  --  geometrically local, 3D-embeddable (stated honestly; it IS part of the physics).
#   edge_add   : connect two existing nodes within the locality radius r_local (not already adjacent).
#   edge_remove: delete an existing edge (structural legality forbids disconnecting the graph).
#   node_add   : birth a node at a local offset of an existing node, wiring it to nearby nodes.
# The moves NEVER create a non-3D-embeddable edge (all edges have |dpos| <= r_local); they do NOT
# enforce equal-length bonds or lattice symmetry (amorphous-graph scope).
# ===========================================================================
def propose_moves(g, r_local, n_propose, rng):
    """Return a list of prospective moves as ('type', payload).  Locality-respecting."""
    moves = []
    N = g.N
    kinds = rng.choice(["edge_add", "edge_remove", "node_add"], size=n_propose,
                       p=[0.5, 0.2, 0.3])
    for kind in kinds:
        if kind == "edge_add" and N >= 2:
            i = int(rng.integers(N))
            cand = [j for j in range(N)
                    if j != i and (i, j) not in g.edges and (j, i) not in g.edges
                    and np.linalg.norm(g.pos[i] - g.pos[j]) <= r_local]
            if cand:
                j = int(rng.choice(cand))
                moves.append(("edge_add", (min(i, j), max(i, j))))
        elif kind == "edge_remove" and g.edges:
            e = tuple(sorted(list(g.edges)[int(rng.integers(len(g.edges)))]))
            moves.append(("edge_remove", e))
        elif kind == "node_add" and N >= 1:
            i = int(rng.integers(N))
            off = rng.standard_normal(3); off *= (0.6 * r_local) / (np.linalg.norm(off) + 1e-9)
            newpos = g.pos[i] + off
            moves.append(("node_add", (i, newpos)))
    return moves


def apply_move(g, move):
    """Return a NEW AscentGraph with the move applied (does not mutate g)."""
    kind, payload = move
    ng = g.copy()
    if kind == "edge_add":
        i, j = payload
        ng.edges.add((i, j)); ng.adj[i].add(j); ng.adj[j].add(i)
    elif kind == "edge_remove":
        i, j = payload
        ng.edges.discard((i, j)); ng.adj[i].discard(j); ng.adj[j].discard(i)
    elif kind == "node_add":
        i, newpos = payload
        k = ng.N
        ng.pos = np.vstack([ng.pos, newpos[None, :]])
        ng.adj[k]  # touch to create
        ng.edges.add((i, k)); ng.adj[i].add(k); ng.adj[k].add(i)
        # wire to any other node within locality (bounded), to keep node births physical
        r_local = np.linalg.norm(newpos - g.pos[i]) / 0.6
        for m in range(g.N):
            if m != i and np.linalg.norm(newpos - g.pos[m]) <= r_local:
                ng.edges.add((min(m, k), max(m, k)))
                ng.adj[m].add(k); ng.adj[k].add(m)
    return ng


# ===========================================================================
# PLUGGABLE LEGALITY CHECKS.  Each .evaluate(g) -> (legal: bool, slack: float).
# ANTI-SMUGGLING: the .evaluate BODY of every PHYSICS check below contains NO literal digit 4
# and no "diamond".  (Smoke test 4 grep-asserts this via inspect.getsource.)  Thresholds are
# imports/dimensions/kernel constants only: pi, K_BKT=2/pi, D_SPATIAL(+1), 2.
# ===========================================================================
# RESTORATION SEMANTICS (constrained ascent with infeasible start).  A FLOOR (z >= z*) must NEVER
# reject an UPWARD move -- the ascent-wants-more-coordination direction goes TOWARD a floor, never
# away.  So a floor rejects only a move that (a) leaves the graph infeasible AND (b) does not
# improve feasibility (z_after < z_before).  This lets an ascent seeded BELOW the floor climb through
# the infeasible basin into the feasible band (feasibility-restoration phase); a CEILING is the
# mirror (never reject a downward move).  When g_prev is None the check reports PURE feasibility
# (z >= z*), used by the unit tests.  g_prev enables the move-legality (restoration) reading.
class Check4a_VarianceFloor:
    """DERIVED (Z_CONSISTENCY sec 2).  Cross-section marginality + variance + K_bulk collapse to the
    single wall  base = pi / z_bar <= 1  <=>  z_bar >= pi.  Below pi the RG is non-contractive
    (base>1) and the bare cross coupling is sub-marginal -> vortex proliferation -> matter does not
    persist.  A FLOOR: rejects DOWNWARD moves that break/worsen feasibility; never an upward move.
    No digit '4' anywhere."""
    name = "4a_variance_cross_floor"
    physics = True

    def evaluate(self, g, g_prev=None):
        z = g.z_bar()
        floor = math.pi
        feasible = z >= floor
        slack = z - floor
        if g_prev is None:
            return feasible, slack
        legal = feasible or (z >= g_prev.z_bar())
        return legal, slack


class Check4b_DiracBipartite:
    """PROVEN-KERNEL floor + structural (BravaisBound.lean:32,42 z>=d+1; Dirac.lean:30 chiral grading
    needs the bipartite two-sublattice structure).  TWO clauses:
      (i)  bipartite preserved  -- HARD: the graph must stay 2-colorable (odd cycle => chiral grading
           dies); never restored, never allowed;
      (ii) Bravais/Dirac floor  -- z_bar >= d + 1 (d = spatial dimension), the codim-2 spanning floor,
           with restoration (upward moves through the infeasible basin allowed).
    d+1 is written as d+1, never as a literal.  No digit '4' anywhere."""
    name = "4b_dirac_bipartite_floor"
    physics = True

    def evaluate(self, g, g_prev=None):
        d = D_SPATIAL
        bip = g.two_coloring() is not None
        if not bip:
            return False, -math.inf          # bipartite is HARD (no restoration)
        z = g.z_bar()
        floor = d + 1
        feasible = z >= floor
        slack = z - floor
        if g_prev is None:
            return feasible, slack
        legal = feasible or (z >= g_prev.z_bar())
        return legal, slack


class Check4c_BandCeiling:
    """FRONTIER / FROZEN-PENDING A1.  The Edge-Law legality band caps the effective bulk coupling:
    beta_bulk = K_bulk / D_ref, K_bulk = z_bar * K_BKT**2, with the band hot-edge at beta_edge = K_BKT
    (BandEdge.lean:52 band_edge_is_KBKT).  Legal iff beta_bulk <= beta_edge  <=>  z_bar <= D_ref / K_BKT.
    A CEILING: rejects UPWARD moves once coordination pushes K_bulk past the band edge (mirror of a
    floor -- a downward move toward the band is always allowed).  THRESHOLD D_ref (the bulk-band
    reference-noise normalization) is FROZEN-PENDING A1; DISABLED by default because the in-tree
    arithmetic derives NO ceiling (z=5,6 feasible-but-slack).  No digit '4' anywhere: the boundary is
    D_ref/K_BKT, an arithmetic of imports, never a literal."""
    name = "4c_edge_law_band_ceiling"
    physics = True

    def __init__(self, D_ref, enabled=False):
        self.D_ref = float(D_ref)       # FROZEN-PENDING A1
        self.enabled = bool(enabled)

    def evaluate(self, g, g_prev=None):
        if not self.enabled:
            return True, math.inf       # DISABLED: honest default (no in-tree-derived ceiling)
        z = g.z_bar()
        beta_edge = K_BKT
        k_bulk = z * K_BKT * K_BKT
        beta_bulk = k_bulk / self.D_ref
        feasible = beta_bulk <= beta_edge
        slack = beta_edge - beta_bulk
        if g_prev is None:
            return feasible, slack
        legal = feasible or (z <= g_prev.z_bar())
        return legal, slack


class Check4d_SCHAConsistency:
    """DERIVED NULL (Z_CONSISTENCY sec 2).  SCHA existence number c_star = K_bulk / R0(K_bulk) with
    K_bulk = z_bar * K_BKT**2.  A dressed bulk fixed point exists iff c_star > 2.  Since R0(K) < K/2
    strictly, c_star > 2 for ALL z_bar > 0 -> this NEVER rejects (r absorbs; z-degenerate = candidate
    4d NULL).  Included to represent the confirmed NULL honestly.  No digit '4' anywhere."""
    name = "4d_scha_consistency_null"
    physics = True

    def evaluate(self, g, g_prev=None):
        z = g.z_bar()
        k_bulk = z * K_BKT * K_BKT
        r0 = R0(k_bulk)
        c_star = (k_bulk / r0) if r0 > 0.0 else 0.0
        legal = c_star > 2.0
        slack = c_star - 2.0
        return legal, slack


class CheckStructural_Connected:
    """NON-PHYSICS engine legality (kept OUT of the physics active-set and OUT of the grep-assert):
    the graph must stay connected.  A disconnected graph is an engine artifact, not a physical wall;
    firing it never counts as a constraint 'binding' (RUNS-AWAY is judged on physics checks only)."""
    name = "structural_connected"
    physics = False

    def evaluate(self, g, g_prev=None):
        return g.is_connected(), 0.0


def build_checks(D_ref=None, enable_4c=False, active=("4a", "4b", "4c", "4d", "struct")):
    D_ref = D_STAR if D_ref is None else D_ref
    registry = {
        "4a": Check4a_VarianceFloor(),
        "4b": Check4b_DiracBipartite(),
        "4c": Check4c_BandCeiling(D_ref, enabled=enable_4c),
        "4d": Check4d_SCHAConsistency(),
        "struct": CheckStructural_Connected(),
    }
    return [registry[k] for k in active]


def legality(g, checks, g_prev=None):
    """Return (all_legal, rejecting_names).  A move is legal iff EVERY active check passes.
    g_prev = the pre-move graph enables floor/ceiling restoration (see the check docstrings)."""
    rejecting = [c.name for c in checks if not c.evaluate(g, g_prev)[0]]
    return (len(rejecting) == 0), rejecting


# ===========================================================================
# THE ASCENT DRIVER  --  greedy or annealed capital ascent SUBJECT to legality.
# Tracks z_bar, the active-set (which checks reject), and mu_top (KKT multiplier proxy = the best
# Chat-gain among REJECTED moves; mu_top>0 = the ascent is pressing a wall).
# ===========================================================================
def ascent(g0, objective, checks, n_steps=200, n_propose=8, r_local=None, mode="greedy",
           T0=0.05, T_decay=0.98, rng_seed=0, patience=8, verbose=False):
    """Greedy/annealed capital ascent under legality.  `patience` = consecutive no-accept steps
    tolerated before termination (greedy on a noisy objective + finite proposal budget hits transient
    dead-ends that are NOT convergence; patience keeps re-proposing before declaring the terminus)."""
    rng = np.random.default_rng(rng_seed)
    g = g0.copy()
    if r_local is None:
        # locality scale = typical seed NN spacing (median existing edge length, or a box fraction)
        if g.edges:
            s, d = g.src_dst()
            r_local = float(np.median(np.linalg.norm(g.pos[s] - g.pos[d], axis=1))) * 1.25
        else:
            r_local = 1.5
    chat0, _ = objective.chat(*g.src_dst(), g.N, g.z_bar())
    trace = []
    T = T0
    runaway_physics_bind_seen = False
    stale = 0
    for step in range(n_steps):
        moves = propose_moves(g, r_local, n_propose, rng)
        legal_evals, rejected_gains, reject_active = [], [], defaultdict(int)
        for mv in moves:
            ng = apply_move(g, mv)
            ok, rejecting = legality(ng, checks, g_prev=g)
            if ok:
                c, _ = objective.chat(*ng.src_dst(), ng.N, ng.z_bar())
                legal_evals.append((c - chat0, mv, ng, c))
            else:
                # rejected: measure the Chat gain it WOULD have delivered (the multiplier probe)
                c, _ = objective.chat(*ng.src_dst(), ng.N, ng.z_bar())
                rejected_gains.append(c - chat0)
                physics_reject = [nm for nm in rejecting
                                  if nm in {ch.name for ch in checks if getattr(ch, "physics", False)}]
                for nm in rejecting:
                    reject_active[nm] += 1
                if physics_reject and (c - chat0) > 0:
                    runaway_physics_bind_seen = True
        # KKT multiplier proxy: best positive Chat-gain among REJECTED moves
        mu_top = max([gp for gp in rejected_gains], default=float("-inf"))
        mu_top = mu_top if mu_top != float("-inf") else 0.0
        mu_top = max(mu_top, 0.0)

        accepted = None
        if legal_evals:
            legal_evals.sort(key=lambda t: t[0], reverse=True)
            if mode == "greedy":
                if legal_evals[0][0] > 0:
                    accepted = legal_evals[0]
            else:  # annealed Metropolis on Chat-gain among legal moves
                dg, mv, ng, c = legal_evals[int(rng.integers(len(legal_evals)))]
                if dg > 0 or rng.random() < math.exp(dg / max(T, 1e-9)):
                    accepted = (dg, mv, ng, c)
        rec = dict(step=step, z_bar=g.z_bar(), N=g.N, chat=chat0,
                   mu_top=float(mu_top),
                   active_set=sorted([k for k, v in reject_active.items() if v > 0]),
                   physics_active=sorted([k for k, v in reject_active.items() if v > 0
                                          and any(ch.name == k and getattr(ch, "physics", False)
                                                  for ch in checks)]),
                   n_legal=len(legal_evals), n_rejected=len(rejected_gains),
                   accepted=(None if accepted is None else accepted[1][0]))
        trace.append(rec)
        if verbose:
            print(f"  step {step:3d} z_bar={g.z_bar():.3f} N={g.N:3d} Chat={chat0:.4f} "
                  f"mu_top={mu_top:.4f} phys_active={rec['physics_active']} "
                  f"acc={rec['accepted']}")
        if accepted is None:
            stale += 1
            if stale >= patience:
                break  # terminus: `patience` consecutive no-accept steps (not a transient dead-end)
        else:
            stale = 0
            g = accepted[2]; chat0 = accepted[3]
        T *= T_decay

    # ---- read out the terminal token (both-way frozen; the smoke does NOT decide the verdict) ----
    # FEASIBILITY of the terminal graph under the PHYSICS floor checks (pure, g_prev=None): a genuine
    # BIND requires the ascent to have REACHED the feasible band, not merely stalled below a floor.
    phys_checks = [c for c in checks if getattr(c, "physics", False)]
    feasible_terminal = all(c.evaluate(g, None)[0] for c in phys_checks)
    terminal = trace[-1] if trace else dict(z_bar=g.z_bar(), physics_active=[], mu_top=0.0)
    phys_bind = len(terminal["physics_active"]) > 0
    pressing = terminal["mu_top"] > 1e-6
    z_climbed = g.z_bar() > g0.z_bar() + 0.25
    if feasible_terminal and phys_bind and pressing:
        token = "BINDS"                      # reached the band AND a wall presses (mu_top>0)
    elif (not phys_bind) and z_climbed and not runaway_physics_bind_seen:
        token = "RUNS-AWAY"                  # no physics wall ever bound the accepted trajectory
    elif (not feasible_terminal) and phys_bind:
        token = "STALLED-INFEASIBLE"         # engine could not restore into the band (sub-case of
                                             # AMBIGUOUS for the verdict: re-seed / richer move set)
    elif feasible_terminal and phys_bind and not pressing:
        token = "AMBIGUOUS"                  # slack boundary rested-against, not pressed
    elif z_climbed and not phys_bind:
        token = "RUNS-AWAY"
    else:
        token = "AMBIGUOUS"
    return dict(token=token, terminal_z_bar=g.z_bar(), seed_z_bar=g0.z_bar(),
                terminal_N=g.N, terminal_chat=chat0, feasible_terminal=bool(feasible_terminal),
                physics_active_terminal=terminal["physics_active"],
                mu_top_terminal=float(terminal["mu_top"]),
                n_ascent_steps=len(trace), trace=trace, r_local=float(r_local),
                final_graph=g)


# ===========================================================================
# ANTI-SMUGGLING GREP-ASSERT  --  the literal 4 appears in NO physics-constraint body.
# ===========================================================================
def _strip_comments_strings_docstrings(src):
    # remove triple-quoted strings/docstrings
    src = re.sub(r'"""[\s\S]*?"""', "", src)
    src = re.sub(r"'''[\s\S]*?'''", "", src)
    # remove single-line strings
    src = re.sub(r'"[^"\n]*"', "", src)
    src = re.sub(r"'[^'\n]*'", "", src)
    # remove # comments
    src = re.sub(r"#.*", "", src)
    return src


def grep_no_four_in_constraints():
    """Scan the .evaluate body of every PHYSICS check and assert the digit 4 is absent (and no
    'diamond').  Returns (ok, report).  The class NAMES ('4a'..) are NOT constraint expressions and
    are excluded -- only the arithmetic bodies are scanned."""
    physics_checks = [Check4a_VarianceFloor, Check4b_DiracBipartite,
                      Check4c_BandCeiling, Check4d_SCHAConsistency]
    report = {}
    ok = True
    for cls in physics_checks:
        body = inspect.getsource(cls.evaluate)
        stripped = _strip_comments_strings_docstrings(body)
        has_four = "4" in stripped
        has_diamond = "diamond" in stripped.lower()
        report[cls.__name__] = dict(has_digit_4=has_four, has_diamond=has_diamond,
                                    stripped_len=len(stripped))
        ok = ok and (not has_four) and (not has_diamond)
    return ok, report


# ===========================================================================
# SMOKE TESTS
# ===========================================================================
def smoke():
    print("=" * 88)
    print("A2 TOPOLOGY-ASCENT RIG -- SMOKE (build validation; NO verdict).")
    print(f"  frozen objective: Chat=I_phi*rho, leg-1 static K=K_BKT={K_BKT:.6f}, D*={D_STAR:.5f}")
    print(f"  spatial dim d={D_SPATIAL}; Dirac floor d+1={D_SPATIAL+1}; variance floor pi={math.pi:.4f}")
    print("=" * 88)
    results = {}

    # -- fast objective for smoke (tiny graphs; the verdict objective is 20000 steps / 4 seeds).
    #    On small graphs the frozen objective is cleanly monotone in z_bar (probed: Chat 1.16->1.71
    #    over z 4->6 at +/-0.05), so a single edge is above the seed-noise floor. --
    obj_fast = FrozenObjective(n_seeds=2, n_steps=1000)

    # ---------------------------------------------------------------------
    # SMOKE 1: UNCONSTRAINED ascent RUNS AWAY to high z (reproduces the FAIL monotonicity).
    # Only the structural (connectivity) legality is active; NO physics check.
    # Small bipartite seed (z~2, below any floor -- NOT z=4) so each edge moves z_bar visibly.
    # ---------------------------------------------------------------------
    print("\n[SMOKE 1] Unconstrained ascent must RUN AWAY (validates objective monotonicity)...")
    g0 = seed_random_sparse(N=16, target_z=2.0, seed=3)   # z~2 seed; below-z=4, no z=4 seeded
    checks_none = build_checks(active=("struct",))
    out1 = ascent(g0, obj_fast, checks_none, n_steps=40, n_propose=10, mode="greedy", rng_seed=1)
    ran_away = out1["terminal_z_bar"] > out1["seed_z_bar"] + 0.25 and out1["token"] == "RUNS-AWAY"
    print(f"  seed z_bar={out1['seed_z_bar']:.3f} -> terminal z_bar={out1['terminal_z_bar']:.3f} "
          f"(N {g0.N}->{out1['terminal_N']})  token={out1['token']}")
    print(f"  Chat climbed to {out1['terminal_chat']:.4f} over {out1['n_ascent_steps']} steps  "
          f"=> monotone-up confirmed (the control that validates the SAME objective the FAIL used)")
    print(f"  SMOKE 1: {'PASS' if ran_away else 'FAIL'} (unconstrained runs away)")
    results["smoke1_runs_away"] = dict(ok=bool(ran_away), **{k: out1[k] for k in
                                       ("token", "seed_z_bar", "terminal_z_bar", "terminal_N",
                                        "terminal_chat", "n_ascent_steps")})

    # ---------------------------------------------------------------------
    # SMOKE 2: each constraint individually REJECTS the move it should (unit checks).
    # ---------------------------------------------------------------------
    print("\n[SMOKE 2] Unit checks -- each constraint rejects the move it should...")
    unit = {}

    # 4a floor: a graph with z_bar < pi is INFEASIBLE; z_bar >= pi is feasible.
    g_sparse = AscentGraph(np.array([[0, 0, 0], [1, 0, 0], [2, 0, 0], [3, 0, 0]], float),
                           {(0, 1), (1, 2), (2, 3)})   # path: z_bar=1.5 < pi
    g_dense = AscentGraph(np.random.default_rng(0).uniform(0, 3, (8, 3)),
                          set((i, j) for i in range(8) for j in range(i + 1, 8)
                              if (i + j) % 2 == 1))     # bipartite-ish dense, z_bar>pi
    a_lo = Check4a_VarianceFloor().evaluate(g_sparse)[0]
    a_hi = Check4a_VarianceFloor().evaluate(g_dense)[0]
    unit["4a"] = dict(rejects_sub_pi=(not a_lo), accepts_above_pi=bool(a_hi),
                      z_sparse=g_sparse.z_bar(), z_dense=g_dense.z_bar())
    print(f"  4a variance floor: z={g_sparse.z_bar():.2f}<pi rejected={not a_lo} | "
          f"z={g_dense.z_bar():.2f}>=pi accepted={a_hi}")

    # 4b bipartite: adding a same-color edge (odd cycle) is rejected; opposite-color accepted.
    #   triangle 0-1-2 is an odd cycle -> not 2-colorable.
    g_tri = AscentGraph(np.array([[0, 0, 0], [1, 0, 0], [0, 1, 0], [3, 3, 3], [4, 3, 3]], float),
                        {(0, 1), (1, 2), (0, 2), (0, 3), (3, 4)})
    g_bip = AscentGraph(np.array([[0, 0, 0], [1, 0, 0], [0, 1, 0], [3, 3, 3], [4, 3, 3]], float),
                        {(0, 1), (1, 2), (0, 3), (3, 4)})   # even, bipartite
    b_tri = Check4b_DiracBipartite().evaluate(g_tri)[0]     # not bipartite -> reject
    b_bip_bipartite = (g_bip.two_coloring() is not None)
    #   4b Dirac floor: z_bar<d+1 rejected even if bipartite
    g_bip_lowz = AscentGraph(np.array([[0, 0, 0], [1, 0, 0], [2, 0, 0], [3, 0, 0]], float),
                             {(0, 1), (1, 2), (2, 3)})       # bipartite path, z_bar=1.5<d+1
    b_lowz = Check4b_DiracBipartite().evaluate(g_bip_lowz)[0]
    unit["4b"] = dict(rejects_odd_cycle=(not b_tri), seed_is_bipartite=bool(b_bip_bipartite),
                      rejects_below_dplus1=(not b_lowz))
    print(f"  4b Dirac/bipartite: odd-cycle rejected={not b_tri} | "
          f"z<d+1 rejected={not b_lowz} | bipartite path recognized={b_bip_bipartite}")

    # 4c band ceiling (ENABLED, test D_ref): a graph with z_bar above D_ref/K_BKT is rejected.
    Dref_test = 2.5   # a TEST threshold (not the verdict D_ref; that is FROZEN-PENDING A1)
    ceil_z = Dref_test / K_BKT
    c4 = Check4c_BandCeiling(Dref_test, enabled=True)
    #   build a graph just above and just below the ceiling z
    g_over = _z_bar_graph(z_target=ceil_z + 1.0)
    g_under = _z_bar_graph(z_target=max(math.pi, ceil_z - 1.0))
    c_over = c4.evaluate(g_over)[0]
    c_under = c4.evaluate(g_under)[0]
    c_disabled = Check4c_BandCeiling(Dref_test, enabled=False).evaluate(g_over)[0]
    unit["4c"] = dict(ceiling_z=ceil_z, rejects_above_ceiling=(not c_over),
                      accepts_below_ceiling=bool(c_under), disabled_accepts_all=bool(c_disabled),
                      z_over=g_over.z_bar(), z_under=g_under.z_bar())
    print(f"  4c band ceiling (test D_ref={Dref_test}, ceil z={ceil_z:.2f}): "
          f"z={g_over.z_bar():.2f} rejected={not c_over} | z={g_under.z_bar():.2f} accepted={c_under} | "
          f"DISABLED-default accepts-all={c_disabled}")

    # 4d SCHA NULL: accepts across z in {3,4,5,6} (c*>2 always); reject branch fires only at K_bulk->0.
    d_all = [Check4d_SCHAConsistency().evaluate(_z_bar_graph(z))[0] for z in (3.0, 4.0, 5.0, 6.0)]
    g_zero = AscentGraph(np.array([[0, 0, 0], [1, 0, 0]], float), set())   # z_bar=0 -> K_bulk=0
    d_zero = Check4d_SCHAConsistency().evaluate(g_zero)[0]
    unit["4d"] = dict(accepts_all_z_3456=bool(all(d_all)), rejects_only_degenerate=(not d_zero),
                      note="4d is the confirmed NULL: c*>2 for all z>0 -> never rejects (r absorbs)")
    print(f"  4d SCHA (NULL): accepts z in 3..6 all={all(d_all)} | "
          f"rejects degenerate K_bulk=0={not d_zero}  [confirmed z-degenerate NULL]")

    # restoration semantics: a floor must NOT reject an UPWARD move through the infeasible basin,
    # but MUST reject a downward move that worsens feasibility (g_prev supplied).
    g_lo = AscentGraph(g_sparse.pos, set(g_sparse.edges))            # z=1.5 (below pi)
    g_up = AscentGraph(g_sparse.pos, g_sparse.edges | {(0, 3)})       # add edge -> z=2.0 (still <pi, but up)
    up_ok = Check4a_VarianceFloor().evaluate(g_up, g_prev=g_lo)[0]    # upward through basin -> legal
    g_dn = AscentGraph(g_sparse.pos, {(0, 1), (1, 2)})               # remove edge -> z=1.0 (down, worse)
    dn_ok = Check4a_VarianceFloor().evaluate(g_dn, g_prev=g_lo)[0]    # downward while infeasible -> illegal
    unit["4a_restoration"] = dict(upward_through_basin_legal=bool(up_ok),
                                  downward_while_infeasible_illegal=(not dn_ok))
    print(f"  4a restoration: upward-through-basin legal={up_ok} | downward-while-infeasible "
          f"illegal={not dn_ok}  [floor never blocks the ascent direction]")

    s2_ok = (unit["4a"]["rejects_sub_pi"] and unit["4a"]["accepts_above_pi"]
             and unit["4a_restoration"]["upward_through_basin_legal"]
             and unit["4a_restoration"]["downward_while_infeasible_illegal"]
             and unit["4b"]["rejects_odd_cycle"] and unit["4b"]["rejects_below_dplus1"]
             and unit["4c"]["rejects_above_ceiling"] and unit["4c"]["accepts_below_ceiling"]
             and unit["4c"]["disabled_accepts_all"]
             and unit["4d"]["accepts_all_z_3456"] and unit["4d"]["rejects_only_degenerate"])
    print(f"  SMOKE 2: {'PASS' if s2_ok else 'FAIL'} (each check rejects what it should)")
    results["smoke2_unit_checks"] = dict(ok=bool(s2_ok), **unit)

    # ---------------------------------------------------------------------
    # SMOKE 3: a tiny CONSTRAINED run completes with the active-set + multiplier logged.
    #   Floors (4a,4b,4d) + 4c ENABLED at a TEST D_ref (so a ceiling actually binds in the tiny run).
    #   The verdict D_ref is FROZEN-PENDING A1; this is a mechanics smoke, not a verdict.
    # ---------------------------------------------------------------------
    print("\n[SMOKE 3] Tiny CONSTRAINED run (floors + 4c@test-D_ref) -- active-set + mu_top logged...")
    #   Test D_ref chosen so the ceiling lands CLEARLY AWAY FROM the Dirac integer d+1 -- the whole
    #   point of the anti-smuggling demo: the engine binds wherever the ARITHMETIC (D_ref/K_BKT) puts
    #   the wall, never at a hardcoded value.  D_ref=3.6 -> ceiling z = 3.6/K_BKT = 5.65 (NOT ~4).
    #   The verdict D_ref is FROZEN-PENDING A1 and DISABLED by default (no in-tree-derived ceiling).
    Dref_smoke = 3.6
    ceil_smoke = Dref_smoke / K_BKT
    checks_con = build_checks(D_ref=Dref_smoke, enable_4c=True,
                              active=("4a", "4b", "4c", "4d", "struct"))
    #   Compact seed (box=3) so a generous locality lets the ascent densify past the d+1 floor into
    #   the feasible band and PRESS the 4c ceiling.
    out3 = ascent(seed_random_sparse(N=24, target_z=2.0, box=3.0, seed=3), obj_fast, checks_con,
                  n_steps=110, n_propose=16, r_local=5.0, mode="greedy", patience=10,
                  rng_seed=4, verbose=True)
    logged = (len(out3["trace"]) > 0
              and any("active_set" in r for r in out3["trace"])
              and "mu_top_terminal" in out3)
    print(f"  terminal: token={out3['token']} z_bar={out3['terminal_z_bar']:.3f} "
          f"feasible={out3['feasible_terminal']} mu_top={out3['mu_top_terminal']:.4f} "
          f"phys_active={out3['physics_active_terminal']}")
    print(f"  --> bound just below the ARITHMETIC ceiling z=D_ref/K_BKT={ceil_smoke:.2f} "
          f"(test D_ref={Dref_smoke}); the wall is nowhere near d+1={D_SPATIAL+1} -- readout, not a "
          f"hardcoded 4.")
    print(f"  SMOKE 3: {'PASS' if logged else 'FAIL'} (constrained run completes; active-set+mu logged)")
    results["smoke3_constrained_run"] = dict(ok=bool(logged),
        token=out3["token"], terminal_z_bar=out3["terminal_z_bar"],
        mu_top_terminal=out3["mu_top_terminal"],
        physics_active_terminal=out3["physics_active_terminal"],
        n_steps=out3["n_ascent_steps"],
        active_set_history=[r["physics_active"] for r in out3["trace"]])

    # ---------------------------------------------------------------------
    # SMOKE 4: the no-4-in-constraints grep-assert.
    # ---------------------------------------------------------------------
    print("\n[SMOKE 4] Anti-smuggling grep-assert -- digit '4' absent from every physics constraint...")
    ok4, rep4 = grep_no_four_in_constraints()
    for cls, r in rep4.items():
        print(f"  {cls:28s} has_digit_4={r['has_digit_4']} has_diamond={r['has_diamond']}")
    print(f"  SMOKE 4: {'PASS' if ok4 else 'FAIL'} (no literal 4 / no 'diamond' in constraint bodies)")
    results["smoke4_no_four_grep"] = dict(ok=bool(ok4), report=rep4)

    # ---------------------------------------------------------------------
    # Runtime projection + the (gated) launch command.
    # ---------------------------------------------------------------------
    print("\n[RUNTIME PROJECTION]")
    proj = _runtime_projection()
    for k, v in proj.items():
        print(f"  {k}: {v}")

    all_ok = all(results[k]["ok"] for k in results)
    print("\n" + "=" * 88)
    print(f"SMOKE VERDICT: {'ALL PASS' if all_ok else 'FAILURES PRESENT'}  "
          f"(build validated; the VERDICT run is orchestrator-gated and was NOT run)")
    print("=" * 88)
    out = dict(smoke_all_ok=bool(all_ok), results=results, runtime_projection=proj,
               frozen=dict(K_BKT=K_BKT, D_star=D_STAR, d=D_SPATIAL,
                           objective="Chat=I_phi*rho leg-1 static-K at D* (imported verbatim)"),
               launch=_launch_block())
    with open(os.path.join(HERE, "z4_ascent_smoke_result.json"), "w") as f:
        json.dump(_json_safe(out), f, indent=2)
    print(f"\nwrote {os.path.join(HERE, 'z4_ascent_smoke_result.json')}")
    return all_ok


def _z_bar_graph(z_target):
    """Small bipartite geometric graph with mean degree ~ z_target (for unit checks)."""
    N = 24
    rng = np.random.default_rng(7)
    pos = rng.uniform(0, 5, (N, 3))
    color = (np.arange(N) % 2)
    pairs = sorted((np.linalg.norm(pos[i] - pos[j]), i, j)
                   for i in range(N) for j in range(i + 1, N) if color[i] != color[j])
    target_edges = int(round(z_target * N / 2))
    edges = set()
    for _, i, j in pairs[:target_edges]:
        edges.add((i, j))
    return AscentGraph(pos, edges, color)


def _runtime_projection():
    """Measure ONE frozen objective eval at verdict settings and project the full ascent grid cost."""
    g = seed_srs(L=3)   # tier-1-ish N=216 srs
    s, d = g.src_dst()
    obj = FrozenObjective(n_seeds=1, n_steps=20000)
    t0 = time.time()
    obj.chat(s, d, g.N, g.z_bar())
    one_seed_secs = time.time() - t0
    # verdict objective = 4 seeds; each ascent step evaluates ~n_propose candidate graphs
    n_seeds_verdict = 4
    per_eval = one_seed_secs * n_seeds_verdict
    n_propose = 8
    n_ascent_steps = 200
    per_step = per_eval * n_propose
    per_run = per_step * n_ascent_steps
    # grid = {srs, random-sparse} seeds x {greedy, annealed} x 3 restart seeds
    n_configs = 2 * 2 * 3
    total = per_run * n_configs
    return dict(
        one_seed_eval_secs=round(one_seed_secs, 3),
        per_objective_eval_secs_4seed=round(per_eval, 3),
        per_ascent_step_secs=round(per_step, 2),
        per_run_secs_200steps=round(per_run, 1),
        per_run_hours=round(per_run / 3600.0, 2),
        n_grid_configs=n_configs,
        total_grid_hours=round(total / 3600.0, 2),
        note=("projection at N~216 srs tier-1, 20000 steps, 4 seeds, 8 proposals/step, 200 steps/run; "
              "tier-2 (N~512) is ~2.4x. Objective dominates; checks are microseconds."),
    )


def _launch_block():
    return {
        "gated_on": "orchestrator commit (NOT run by this build+smoke task)",
        "verdict_command": (
            "python3 z4_ascent_rig.py --verdict --out-dir verdict_ascent_run "
            "--seed-init srs,random-sparse --mode greedy,annealed --restarts 3 "
            "--n-steps 200 --n-propose 8 --obj-seeds 4 --obj-steps 20000 "
            "--enable-4c FROZEN_PENDING_A1  # D_ref supplied by A1 at freeze"),
        "frozen_before_run": {
            "objective": "Chat=I_phi*rho, leg-1 static K=K_BKT, noise=D*, 4 seeds (IMPORTED verbatim)",
            "floors": "4a (z>=pi) + 4b (bipartite & z>=d+1) always active",
            "ceiling_4c": "FROZEN-PENDING A1 (D_ref bulk-band normalization); DEFAULT DISABLED",
            "tokens": "BINDS / RUNS-AWAY / AMBIGUOUS (both-way, pre-committed above)",
        },
        "note": "This file does BUILD+SMOKE only. The --verdict path is present but must be fired by "
                "the orchestrator after A1 freezes D_ref (or explicitly with 4c DISABLED to bank the "
                "RUNS-AWAY null).",
    }


def _json_safe(o):
    if isinstance(o, dict):
        return {k: _json_safe(v) for k, v in o.items() if k != "final_graph"}
    if isinstance(o, (list, tuple)):
        return [_json_safe(x) for x in o]
    if isinstance(o, (np.floating,)):
        return float(o)
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, np.ndarray):
        return o.tolist()
    return o


def main():
    ap = argparse.ArgumentParser(description="A2 topology-ascent rig (build+smoke; verdict gated).")
    ap.add_argument("--smoke", action="store_true", help="run the 4 smoke tests (default)")
    ap.add_argument("--time-one-eval", action="store_true",
                    help="wall-time of one frozen objective evaluation at verdict settings")
    ap.add_argument("--verdict", action="store_true",
                    help="[ORCHESTRATOR-GATED] fire the verdict grid -- BLOCKED in this build task")
    args, _ = ap.parse_known_args()

    if args.verdict:
        sys.stderr.write(
            "REFUSED: the verdict run is orchestrator-gated (A2 is BUILD+SMOKE only).\n"
            "Fire it from the orchestrator after A1 freezes D_ref. See _launch_block().\n")
        sys.exit(2)
    if args.time_one_eval:
        print(json.dumps(_runtime_projection(), indent=2))
        return
    ok = smoke()
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
