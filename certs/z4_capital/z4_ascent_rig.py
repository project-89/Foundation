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

  TOKEN "BINDS"    <=> the ascent terminates with z_bar pinned at a boundary where a DIRECTION-RELEVANT
                       PHYSICS wall is TIGHT AND the KKT multiplier proxy mu_top > 0 (a positive-Chat
                       move exists but is rejected by THAT wall).  DIRECTION-RELEVANT (the INCOHERENCE
                       GUARD, sec 7.5, referee blocker 1): the ascent's MEASURED direction sign(dChat/dz)
                       decides which wall can halt it -- (direction UP & a CEILING tight) OR (direction
                       DOWN & a FLOOR tight).  A FLOOR alone (4a ceil(pi), 4b d+1/bipartite parity) under
                       an UP ascent can NEVER emit BINDS -- a floor binds only a downward ascent.  mu_top
                       counts ONLY direction-relevant rejections (ceiling-if-UP / floor-if-DOWN); parity
                       / connectivity / null rejections are EXCLUDED (blocker 2 -- they manufactured a
                       spurious mu_top>0 that latched the run away from RUNS-AWAY).  The integer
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
  (all floors satisfied) AND a DIRECTION-RELEVANT wall pressing (mu_top > 0) -- a stall below a floor
  is neither, and a floor tight under an UP ascent is RUNS-AWAY, not BINDS.

  === REFEREE AMENDMENT (2026-07-06, PRE-GATE; the gate has NOT opened, no verdict run) ===
  The staged rig was REFEREE-BLOCKED: biased toward BINDS (the honest RUNS-AWAY null was mechanically
  unreachable).  THREE fixes, all here, mirrored in docs/Z4_ASCENT_PREREG_2026-07-06.md "AMENDMENT":
    (1) INCOHERENCE GUARD (sec 7.5): BINDS requires a DIRECTION-RELEVANT wall (ceiling-if-UP /
        floor-if-DOWN) -- floors can no longer emit BINDS against the measured UP ascent (token logic,
        ascent()).
    (2) mu_top counts ONLY direction-relevant rejections -- parity/structural/null rejections (which
        carry positive Chat-gain ALWAYS) are excluded, so they can't manufacture mu_top>0 (ascent()).
    (3) RECONCILED with the prereg sec 3.7/sec 6 pre-commit: the floors-only DEFAULT (4a+4b+struct, 4c
        DISABLED) now ACTUALLY emits RUNS-AWAY (smoke ARM b), a LOCALITY-SENSITIVITY arm (r_local grid;
        a z=4 halt must be locality-STABLE to count) is added to the verdict grid, and the LIVE-TWIST
        BUDGET-CONSERVING arm (per-bond K=budget/E; sign(dChat/dz) MEASURED & logged per step) is
        first-class (smoke ARM d) -- if the direction flips DOWN the z=4 FLOORS become the live walls.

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
  python3 z4_ascent_rig.py --smoke                 # smoke arms a/b/c/d + units + grep + launch + runtime
  python3 z4_ascent_rig.py --time-one-eval         # wall-time of one frozen objective evaluation
  # THE VERDICT RUN IS ORCHESTRATOR-GATED AND IS NOT INVOKED HERE.
"""
import os, sys, json, argparse, math, time, inspect, re, subprocess
from collections import defaultdict, deque, Counter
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

    def __init__(self, n_seeds=4, n_steps=20000, D=None, r=6.0, k_init=None,
                 conserve_budget=False, budget=None):
        self.n_seeds = int(n_seeds)
        self.n_steps = int(n_steps)
        self.D = float(D_STAR if D is None else D)          # frozen regime dial
        self.r = float(r)
        self.k_init = float(K_BKT if k_init is None else k_init)   # leg-1 static K = K_BKT
        # BUDGET-CONSERVING (LIVE-TWIST) mode (prereg sec 2 / sec 3.7c; referee blocker 4): hold the total
        # coupling budget SUM(K) fixed so per-bond K = budget/E DILUTES as z grows.  `budget` is set by the
        # ascent from the SEED (= K_BKT * E_seed, z-free -- no literal 4).  Static-K mode leaves K=K_BKT.
        self.conserve_budget = bool(conserve_budget)
        self.budget = None if budget is None else float(budget)
        self.n_evals = 0
        self.eval_secs = 0.0

    def chat(self, src, dst, N, z_bar):
        """Return (Chat_mean, aux) for a graph.  leg-1 static-K (eta_K=0), noise=D*, frozen seeds.
        In conserve_budget mode the per-bond K = budget/E DILUTES with edge count (the LIVE-TWIST): this
        is what lets sign(dChat/dz) FLIP DOWN, making the z=4 FLOORS the live walls (blocker 4)."""
        t0 = time.time()
        src = np.asarray(src, int); dst = np.asarray(dst, int)
        E = int(len(src))
        if self.conserve_budget and self.budget is not None and E > 0:
            k_bond = self.budget / E          # conserved SUM(K) spread over E bonds (diluting)
        else:
            k_bond = self.k_init              # static per-bond K = K_BKT (leg-1)
        chats, iphis = [], []
        for s in range(self.n_seeds):
            theta, K, _ = run_dynamics_frozen(
                src, dst, N, r=self.r, eta_K=0.0, K_init=k_bond,
                n_steps=self.n_steps, noise=self.D, seed=s)
            m = measure_frozen(theta, K, src, dst, N, z_bar)
            chats.append(m["C_hat"]); iphis.append(m["I_phi"])
        self.n_evals += 1
        self.eval_secs += time.time() - t0
        return float(np.mean(chats)), dict(I_phi=float(np.mean(iphis)),
                                           C_hat_std=float(np.std(chats)),
                                           k_bond=float(k_bond))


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
    wall_type = "floor"          # binds only against a DOWNward ascent (INCOHERENCE GUARD, sec 7.5)

    def evaluate(self, g, g_prev=None):
        z = g.z_bar()
        floor = math.pi
        feasible = z >= floor
        slack = z - floor
        if g_prev is None:
            return feasible, slack, (None if feasible else "floor")
        legal = feasible or (z >= g_prev.z_bar())
        return legal, slack, (None if legal else "floor")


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
    wall_type = "floor"          # the d+1 clause is a FLOOR; the parity clause is STRUCTURAL (never a
                                 # directional wall) -- INCOHERENCE GUARD + mu_top exclusion (sec 7.5)

    def evaluate(self, g, g_prev=None):
        d = D_SPATIAL
        bip = g.two_coloring() is not None
        if not bip:
            # bipartite is HARD & STRUCTURAL: never restored, and a same-color (odd-cycle) rejection is
            # NOT a directional wall -> its (always-positive) Chat-gain must be EXCLUDED from mu_top.
            return False, -math.inf, "parity"
        z = g.z_bar()
        floor = d + 1
        feasible = z >= floor
        slack = z - floor
        if g_prev is None:
            return feasible, slack, (None if feasible else "floor")
        legal = feasible or (z >= g_prev.z_bar())
        return legal, slack, (None if legal else "floor")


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
    wall_type = "ceiling"        # binds only against an UPward ascent (the direction that halts dChat/dz>0)

    def __init__(self, D_ref, enabled=False):
        self.D_ref = float(D_ref)       # FROZEN-PENDING A1
        self.enabled = bool(enabled)

    def evaluate(self, g, g_prev=None):
        if not self.enabled:
            return True, math.inf, None    # DISABLED: honest default (no in-tree-derived ceiling)
        z = g.z_bar()
        beta_edge = K_BKT
        k_bulk = z * K_BKT * K_BKT
        beta_bulk = k_bulk / self.D_ref
        feasible = beta_bulk <= beta_edge
        slack = beta_edge - beta_bulk
        if g_prev is None:
            return feasible, slack, (None if feasible else "ceiling")
        legal = feasible or (z <= g_prev.z_bar())
        return legal, slack, (None if legal else "ceiling")


class Check4d_SCHAConsistency:
    """DERIVED NULL (Z_CONSISTENCY sec 2).  SCHA existence number c_star = K_bulk / R0(K_bulk) with
    K_bulk = z_bar * K_BKT**2.  A dressed bulk fixed point exists iff c_star > 2.  Since R0(K) < K/2
    strictly, c_star > 2 for ALL z_bar > 0 -> this NEVER rejects (r absorbs; z-degenerate = candidate
    4d NULL).  Included to represent the confirmed NULL honestly.  No digit '4' anywhere."""
    name = "4d_scha_consistency_null"
    physics = True
    wall_type = "null"           # z-degenerate NULL: never rejects; never a directional wall

    def evaluate(self, g, g_prev=None):
        z = g.z_bar()
        k_bulk = z * K_BKT * K_BKT
        r0 = R0(k_bulk)
        c_star = (k_bulk / r0) if r0 > 0.0 else 0.0
        legal = c_star > 2.0
        slack = c_star - 2.0
        return legal, slack, (None if legal else "null")


class CheckStructural_Connected:
    """NON-PHYSICS engine legality (kept OUT of the physics active-set and OUT of the grep-assert):
    the graph must stay connected.  A disconnected graph is an engine artifact, not a physical wall;
    firing it never counts as a constraint 'binding' (RUNS-AWAY is judged on physics checks only)."""
    name = "structural_connected"
    physics = False
    wall_type = "structural"     # engine legality, NOT a directional wall -> excluded from mu_top

    def evaluate(self, g, g_prev=None):
        ok = g.is_connected()
        return ok, 0.0, (None if ok else "connectivity")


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


def legality_detail(g, checks, g_prev=None):
    """Like legality(), but returns the REJECTION DETAILS so the DIRECTION-RELEVANT KKT multiplier can
    be computed (referee blockers 1+2; sec 7.5).  Returns (all_legal, rej) with
    rej = [(name, wall_type, reason), ...] for every REJECTING check.  `reason` in
    {'floor','ceiling','parity','connectivity','null'} is what the direction filter reads: ONLY a
    'ceiling' rejection counts toward mu_top when the measured ascent is UP, ONLY a 'floor' rejection
    when DOWN.  'parity'/'connectivity'/'null' (structural / z-degenerate) NEVER count -- that exclusion
    is exactly the fix for the manufactured-mu_top latch (same-color/bipartite-parity rejections)."""
    rej = []
    for c in checks:
        res = c.evaluate(g, g_prev)
        legal = res[0]
        reason = res[2] if len(res) > 2 else None
        if not legal:
            rej.append((c.name, getattr(c, "wall_type", "structural"), reason))
    return (len(rej) == 0), rej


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
    # BUDGET-CONSERVING (LIVE-TWIST) setup (blocker 4): freeze the conserved budget at the SEED value so
    # per-bond K = budget/E dilutes with z.  budget = K_BKT * E_seed is z-free (no literal 4).  Static-K
    # runs leave the objective untouched (conserve_budget=False).
    if getattr(objective, "conserve_budget", False):
        objective.budget = K_BKT * max(len(g0.edges), 1)
    chat0, _ = objective.chat(*g.src_dst(), g.N, g.z_bar())
    trace = []
    T = T0
    stale = 0
    for step in range(n_steps):
        moves = propose_moves(g, r_local, n_propose, rng)
        legal_evals, reject_active = [], defaultdict(int)
        move_probes = []        # (dz, dc, kind) for EVERY proposed move -> the MEASURED ascent DIRECTION
        rejected_records = []   # (dc, rej) per rejected move; rej=[(name,wall_type,reason),...]
        for mv in moves:
            ng = apply_move(g, mv)
            ok, rej = legality_detail(ng, checks, g_prev=g)
            c, _ = objective.chat(*ng.src_dst(), ng.N, ng.z_bar())
            dz = ng.z_bar() - g.z_bar()
            dc = c - chat0
            move_probes.append((dz, dc, mv[0]))
            if ok:
                legal_evals.append((dc, mv, ng, c))
            else:
                rejected_records.append((dc, rej))
                for (nm, wt, reason) in rej:
                    reject_active[nm] += 1
        # ---- MEASURED ascent direction: slope of dChat vs dz (blocker 4; prereg sec 3 direction test).
        #      Use PURE degree moves (edge_add/edge_remove: dz=+/-2/N at fixed N) so this is d(Chat)/dz,
        #      falling back to all moves if none.  In static-K it comes out UP; a diluting budget can
        #      flip it DOWN. ----
        edge_pb = [(dz, dc) for (dz, dc, kd) in move_probes
                   if kd in ("edge_add", "edge_remove") and abs(dz) > 1e-9]
        pb = edge_pb if edge_pb else [(dz, dc) for (dz, dc, kd) in move_probes if abs(dz) > 1e-9]
        den = sum(dz * dz for (dz, dc) in pb)
        slope = (sum(dz * dc for (dz, dc) in pb) / den) if den > 0.0 else 0.0
        if slope > 1e-9:
            direction, relevant_reason = "UP", "ceiling"     # presses UP -> only a CEILING can halt it
        elif slope < -1e-9:
            direction, relevant_reason = "DOWN", "floor"     # presses DOWN -> only a FLOOR can halt it
        else:
            direction, relevant_reason = "FLAT", None
        # ---- KKT multiplier proxy = best positive dChat among moves rejected by the DIRECTION-RELEVANT
        #      WALL ONLY (ceiling-reason if UP, floor-reason if DOWN; blockers 1+2).  Parity / connectivity
        #      / null and wrong-direction rejections are EXCLUDED -- they manufactured a spurious mu_top>0
        #      that latched the run away from the honest RUNS-AWAY null. ----
        mu_candidates, relevant_press, relevant_tight = [], set(), set()
        for (dc, rej) in rejected_records:
            hit = [nm for (nm, wt, reason) in rej if reason == relevant_reason]
            if hit:
                relevant_tight.update(hit)
                if dc > 0:
                    relevant_press.update(hit)
                    mu_candidates.append(dc)
        mu_top = max(mu_candidates, default=0.0)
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
                   mu_top=float(mu_top), dChat_dz=float(slope), direction=direction,
                   relevant_active=sorted(relevant_press), relevant_tight=sorted(relevant_tight),
                   active_set=sorted([k for k, v in reject_active.items() if v > 0]),
                   physics_active=sorted([k for k, v in reject_active.items() if v > 0
                                          and any(ch.name == k and getattr(ch, "physics", False)
                                                  for ch in checks)]),
                   n_legal=len(legal_evals), n_rejected=len(rejected_records),
                   accepted=(None if accepted is None else accepted[1][0]))
        trace.append(rec)
        if verbose:
            print(f"  step {step:3d} z_bar={g.z_bar():.3f} N={g.N:3d} Chat={chat0:.4f} "
                  f"dir={direction} dCdz={slope:+.4f} mu_top={mu_top:.4f} "
                  f"rel_active={rec['relevant_active']} phys_active={rec['physics_active']} "
                  f"acc={rec['accepted']}")
        if accepted is None:
            stale += 1
            if stale >= patience:
                break  # terminus: `patience` consecutive no-accept steps (not a transient dead-end)
        else:
            stale = 0
            g = accepted[2]; chat0 = accepted[3]
        T *= T_decay

    # ---- read out the terminal token (both-way frozen, DIRECTION-AWARE; the smoke decides NOTHING) ----
    # A genuine BIND requires (i) the terminus FEASIBLE (in the band, not stalled below a floor) AND
    # (ii) a DIRECTION-RELEVANT wall pressing: a CEILING if the MEASURED ascent is UP, a FLOOR if DOWN.
    # INCOHERENCE GUARD (sec 7.5, blocker 1): a floor tight under an UP ascent -- or a ceiling under a
    # DOWN ascent -- can NEVER emit BINDS; `relevant_active` is empty by construction in that case, so
    # such a run reads RUNS-AWAY (or AMBIGUOUS), never BINDS.
    phys_checks = [c for c in checks if getattr(c, "physics", False)]
    feasible_terminal = all(c.evaluate(g, None)[0] for c in phys_checks)
    terminal = trace[-1] if trace else dict(z_bar=g.z_bar(), physics_active=[], mu_top=0.0,
                                            direction="FLAT", relevant_active=[], dChat_dz=0.0)
    # terminal ascent direction: robust mean slope over the final stall window (fallback = trajectory)
    win = [r["dChat_dz"] for r in trace[-max(1, patience):]] if trace else []
    slope_bar = float(np.mean(win)) if win else 0.0
    if slope_bar > 1e-9:
        terminal_direction = "UP"
    elif slope_bar < -1e-9:
        terminal_direction = "DOWN"
    else:
        dz_traj = g.z_bar() - g0.z_bar()
        terminal_direction = "UP" if dz_traj > 1e-9 else ("DOWN" if dz_traj < -1e-9 else "FLAT")
    relevant_active_terminal = terminal.get("relevant_active", [])
    pressing = terminal["mu_top"] > 1e-6           # direction-relevant multiplier (blocker 2 filtered)
    z_moved = abs(g.z_bar() - g0.z_bar()) > 0.25
    # INCOHERENCE-GUARD diagnostic: a physics wall is tight at halt but NONE is direction-relevant
    # (the old rig would have mislabeled this a BIND; now it CANNOT).
    incoherence_guard_fired = bool(feasible_terminal and terminal["physics_active"]
                                   and not relevant_active_terminal)
    if feasible_terminal and pressing and relevant_active_terminal:
        token = "BINDS"                      # direction-relevant wall (ceiling-if-UP / floor-if-DOWN) presses
    elif (not feasible_terminal) and len(terminal["physics_active"]) > 0:
        token = "STALLED-INFEASIBLE"         # engine could not restore into the band (-> AMBIGUOUS)
    elif z_moved and not pressing:
        token = "RUNS-AWAY"                  # ran to the cap; NO direction-relevant wall pressed
    elif feasible_terminal and relevant_active_terminal and not pressing:
        token = "AMBIGUOUS"                  # rested against the relevant wall, mu~0
    else:
        token = "AMBIGUOUS"
    return dict(token=token, terminal_z_bar=g.z_bar(), seed_z_bar=g0.z_bar(),
                terminal_N=g.N, terminal_chat=chat0, feasible_terminal=bool(feasible_terminal),
                terminal_direction=terminal_direction, dChat_dz_terminal=float(slope_bar),
                physics_active_terminal=terminal["physics_active"],
                relevant_active_terminal=relevant_active_terminal,
                incoherence_guard_fired=incoherence_guard_fired,
                mu_top_terminal=float(terminal["mu_top"]),
                budget_conserved=bool(getattr(objective, "conserve_budget", False)),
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
    # SMOKE 1b  [ARM b -- THE REFEREE'S SPURIOUS-BINDS CASE, NOW CLEAN].
    # FLOORS-ONLY DEFAULT config (4a + 4b + 4d-null + struct, 4c DISABLED) must RUN AWAY.
    # The pre-fix rig emitted BINDS at z~6-7 every seed because floor + bipartite-parity rejections
    # (which always carry positive Chat-gain) manufactured mu_top>0 and a nonempty physics active-set.
    # After blockers 1+2: the measured ascent is UP, the only physics walls are FLOORS (wrong
    # direction) + the 4d NULL, no ceiling exists -> mu_top(direction-relevant)=0 -> clean RUNS-AWAY.
    # This is the DEFAULT config the prereg sec 3.7/sec 6 pre-commits as "floors-only => RUNS-AWAY".
    # ---------------------------------------------------------------------
    print("\n[SMOKE 1b / ARM b] Floors-only DEFAULT (4c DISABLED) must RUN AWAY (referee's spurious-BINDS "
          "case, now clean)...")
    checks_default = build_checks(enable_4c=False, active=("4a", "4b", "4c", "4d", "struct"))
    b_ok_all, b_rows = True, []
    for sd in (3, 5, 7):
        g0b = seed_random_sparse(N=20, target_z=2.0, box=3.0, seed=sd)
        outb = ascent(g0b, obj_fast, checks_default, n_steps=60, n_propose=12, r_local=5.0,
                      mode="greedy", patience=8, rng_seed=sd)
        clean = (outb["token"] == "RUNS-AWAY")
        b_ok_all = b_ok_all and clean
        b_rows.append(dict(seed=sd, token=outb["token"], seed_z=round(outb["seed_z_bar"], 3),
                           term_z=round(outb["terminal_z_bar"], 3), dir=outb["terminal_direction"],
                           mu_top=round(outb["mu_top_terminal"], 5),
                           phys_active=outb["physics_active_terminal"],
                           rel_active=outb["relevant_active_terminal"],
                           guard_fired=outb["incoherence_guard_fired"]))
        print(f"  seed {sd}: z {outb['seed_z_bar']:.2f}->{outb['terminal_z_bar']:.2f} "
              f"dir={outb['terminal_direction']} token={outb['token']} "
              f"mu_top={outb['mu_top_terminal']:.4f} phys_active={outb['physics_active_terminal']} "
              f"rel_active={outb['relevant_active_terminal']} guard_fired={outb['incoherence_guard_fired']}")
    print(f"  SMOKE 1b: {'PASS' if b_ok_all else 'FAIL'} (floors-only DEFAULT RUNS-AWAY every seed; "
          f"no spurious BIND -- the honest null is now reachable)")
    results["smoke1b_floors_only_runs_away"] = dict(ok=bool(b_ok_all), rows=b_rows)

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
    # SMOKE 3  [ARM c -- THE CEILING CHANNEL FIRES WHEN IT SHOULD].
    # 4c ENABLED at the frozen operating D_ref=D* -> the CEILING at z = D_ref/K_BKT = 5.02 (the prereg
    # sec 3.4 arithmetic: SCHA cos_eff<=1 caps z at 5 for r~6).  Under the UP ascent this direction-
    # relevant CEILING must HALT the run at z~5 with 4c tight and mu_top>0 -> token BINDS.  This is the
    # positive control proving the BINDS channel is not dead (it fires against a genuine ceiling).
    # ANTI-SMUGGLING: the wall is the arithmetic D_ref/K_BKT, NOT a literal 4; here it lands at ~5.
    # ---------------------------------------------------------------------
    print("\n[SMOKE 3 / ARM c] 4c ENABLED at D_ref=D* -> CEILING binds; ascent HALTS at z~5 (4c tight, "
          "mu_top>0, dir UP)...")
    Dref_smoke = D_STAR
    ceil_smoke = Dref_smoke / K_BKT
    ceiling_name = "4c_edge_law_band_ceiling"
    checks_con = build_checks(D_ref=Dref_smoke, enable_4c=True,
                              active=("4a", "4b", "4c", "4d", "struct"))
    #   Compact seed (box=3) so a generous locality lets the ascent densify past the d+1 floor into
    #   the feasible band and PRESS the 4c ceiling.
    out3 = ascent(seed_random_sparse(N=24, target_z=2.0, box=3.0, seed=3), obj_fast, checks_con,
                  n_steps=140, n_propose=16, r_local=5.0, mode="greedy", patience=12,
                  rng_seed=4, verbose=True)
    binds_on_ceiling = (out3["token"] == "BINDS"
                        and ceiling_name in out3["relevant_active_terminal"]
                        and out3["terminal_direction"] == "UP")
    near_ceiling = abs(out3["terminal_z_bar"] - ceil_smoke) < 1.0
    s3_ok = bool(binds_on_ceiling and near_ceiling)
    print(f"  terminal: token={out3['token']} z_bar={out3['terminal_z_bar']:.3f} "
          f"dir={out3['terminal_direction']} feasible={out3['feasible_terminal']} "
          f"mu_top={out3['mu_top_terminal']:.4f} rel_active={out3['relevant_active_terminal']}")
    print(f"  --> halted just below the ARITHMETIC ceiling z=D_ref/K_BKT={ceil_smoke:.2f} "
          f"(D_ref=D*={Dref_smoke:.4f}); a CEILING pressing an UP ascent -- readout at ~5, "
          f"NOT the floor integer d+1={D_SPATIAL+1}, NOT a hardcoded value.")
    print(f"  SMOKE 3: {'PASS' if s3_ok else 'FAIL'} (BINDS on the 4c ceiling at z~5 under an UP ascent)")
    results["smoke3_ceiling_binds"] = dict(ok=s3_ok,
        token=out3["token"], terminal_z_bar=out3["terminal_z_bar"],
        terminal_direction=out3["terminal_direction"],
        mu_top_terminal=out3["mu_top_terminal"],
        relevant_active_terminal=out3["relevant_active_terminal"],
        ceiling_z=ceil_smoke, n_steps=out3["n_ascent_steps"])

    # ---------------------------------------------------------------------
    # SMOKE 3b  [ARM d -- THE LIVE-TWIST: BUDGET-CONSERVING mode measures & LOGS the ascent DIRECTION].
    # Total SUM(K) held fixed at the seed => per-bond K = budget/E DILUTES with z (prereg sec 2/sec 3.7c).
    # The DIRECTION sign(dChat/dz) is measured & logged every step: if it flips DOWN the z=4 FLOORS
    # (4a ceil(pi), 4b d+1) become the LIVE walls and the honest halt-at-4 channel is (dir DOWN & floor
    # tight & mu_floor>0).  This arm asserts only that the mode RUNS and the direction is LOGGED per
    # step (it does NOT run the verdict).  Seed is feasible (z~5, above the floors) so a DOWN turnover
    # can descend toward the floor.
    # ---------------------------------------------------------------------
    print("\n[SMOKE 3b / ARM d] BUDGET-CONSERVING (LIVE-TWIST): per-bond K=budget/E; DIRECTION logged/step...")
    obj_budget = FrozenObjective(n_seeds=2, n_steps=1000, conserve_budget=True)
    g0d = seed_random_sparse(N=22, target_z=5.0, box=3.0, seed=2)   # feasible seed (z~5, above floors)
    checks_floors = build_checks(enable_4c=False, active=("4a", "4b", "4d", "struct"))
    outd = ascent(g0d, obj_budget, checks_floors, n_steps=50, n_propose=12, r_local=5.0,
                  mode="greedy", patience=8, rng_seed=2, verbose=False)
    dirs_logged = (len(outd["trace"]) > 0
                   and all(("direction" in r and "dChat_dz" in r) for r in outd["trace"]))
    budget_set = obj_budget.budget is not None
    dir_hist = [r["direction"] for r in outd["trace"]]
    d_ok = bool(dirs_logged and budget_set and outd.get("budget_conserved"))
    print(f"  budget = K_BKT*E_seed = {obj_budget.budget:.3f} (E_seed={len(g0d.edges)}); per-bond K "
          f"seed = {obj_budget.budget/max(len(g0d.edges),1):.4f} (=K_BKT); direction logged all "
          f"{len(outd['trace'])} steps = {dirs_logged}")
    print(f"  seed z={outd['seed_z_bar']:.2f} -> terminal z={outd['terminal_z_bar']:.2f} "
          f"terminal_dir={outd['terminal_direction']} token={outd['token']} "
          f"mu_top={outd['mu_top_terminal']:.4f} rel_active={outd['relevant_active_terminal']}")
    print(f"  direction trajectory (first 12 steps): {dir_hist[:12]}")
    print(f"  SMOKE 3b: {'PASS' if d_ok else 'FAIL'} (budget-conserving mode runs; direction logged per step)")
    results["smoke3b_budget_direction"] = dict(ok=d_ok, budget=obj_budget.budget,
        E_seed=len(g0d.edges), token=outd["token"], seed_z=outd["seed_z_bar"],
        terminal_z=outd["terminal_z_bar"], terminal_direction=outd["terminal_direction"],
        mu_top_terminal=outd["mu_top_terminal"],
        relevant_active_terminal=outd["relevant_active_terminal"],
        direction_first12=dir_hist[:12])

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
    # grid = {srs, random-sparse, ring} seeds x {greedy, annealed} x 3 restarts x {static, conserve}
    #        budget arm (blocker 4) x {r_local 3,5,8} locality-sensitivity arm (blocker 3)
    n_seed_inits, n_modes, n_restarts, n_budget, n_rlocal = 3, 2, 3, 2, 3
    n_configs_core = n_seed_inits * n_modes * n_restarts             # 18 (as before, seed x mode x restart)
    n_configs = n_configs_core * n_budget * n_rlocal                # + budget(2) x locality(3) arms = 108
    total = per_run * n_configs
    return dict(
        one_seed_eval_secs=round(one_seed_secs, 3),
        per_objective_eval_secs_4seed=round(per_eval, 3),
        per_ascent_step_secs=round(per_step, 2),
        per_run_secs_200steps=round(per_run, 1),
        per_run_hours=round(per_run / 3600.0, 2),
        n_grid_configs_core=n_configs_core,
        n_grid_configs=n_configs,
        total_grid_hours=round(total / 3600.0, 2),
        note=("projection at N~216 srs tier-1, 20000 steps, 4 seeds, 8 proposals/step, 200 steps/run; "
              "grid = 3 seed-inits x 2 modes x 3 restarts x 2 budget-modes x 3 r_local (blockers 3+4 arms); "
              "tier-2 (N~512) is ~2.4x. Objective dominates; checks are microseconds. The locality arm "
              "can be a cheaper sub-sweep on the winning config rather than the full cross-product."),
    )


def _launch_block():
    return {
        "gated_on": "orchestrator gate commit (git-clean rig+prereg) + --confirm-verdict",
        "verdict_command": (
            "python3 z4_ascent_rig.py --verdict --confirm-verdict --out-dir verdict_ascent_run "
            "--seed-init srs,random-sparse --budget-mode static,conserve --mode annealed "
            "--restarts 2 --r-local 5 --enable-4c 3.19573 "     # 4c ON at the frozen z-free D* (ceiling z~5.02)
            "--n-steps 200 --n-propose 8 --obj-seeds 4 --obj-steps 20000  "
            "# 8 cells; the gate REFUSES until the rig+prereg are committed clean"),
        "verdict_command_full_grid_note": (
            "the wider arms (--seed-init +ring, --mode greedy,annealed, --restarts 3, --r-local 3,5,8) "
            "are the locality/path-robustness superset; the gated launch runs the 8-cell core above"),
        "frozen_before_run": {
            "objective": "Chat=I_phi*rho, leg-1 static K=K_BKT, noise=D*, 4 seeds (IMPORTED verbatim)",
            "floors": "4a (z>=pi) + 4b (bipartite & z>=d+1) always active",
            "ceiling_4c": "FROZEN-PENDING A1 (D_ref bulk-band normalization); DEFAULT DISABLED",
            "budget_arm": "static (per-bond K=K_BKT) AND conserve (per-bond K=budget/E, budget=K_BKT*E_seed; "
                          "sign(dChat/dz) MEASURED & logged per step -- if it flips DOWN the z=4 FLOORS "
                          "become the live walls: the honest halt-at-4 channel, blocker 4)",
            "locality_arm": "r_local in {3,5,8}: the halt-z is move-set-locality dependent, so a z=4 halt "
                            "must be LOCALITY-STABLE across r_local to count as a selection (blocker 3; "
                            "prereg AMENDMENT sec 7.5). A locality-unstable halt maps to AMBIGUOUS.",
            "tokens": "BINDS (DIRECTION-RELEVANT wall: ceiling-if-UP / floor-if-DOWN) / RUNS-AWAY / "
                      "AMBIGUOUS (both-way, pre-committed above; INCOHERENCE GUARD sec 7.5 enforced)",
        },
        "note": "This file does BUILD+SMOKE only. The --verdict path is present but must be fired by "
                "the orchestrator after A1 freezes D_ref (or explicitly with 4c DISABLED to bank the "
                "RUNS-AWAY null). Referee blockers 1-4 are fixed and smoke-validated; the gate is NOT open.",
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


# ===========================================================================
# THE VERDICT RUNNER  --  orchestrator-GATED grid ascent + FROZEN §6 adjudication.
# Wires the IN-FILE machinery (ascent() / FrozenObjective / build_checks) into the
# pre-registered grid.  Touches NONE of the physics and NONE of the ascent() token
# logic (rig:686-732, referee-fixed); it only ORCHESTRATES cells, checkpoints, and
# adjudicates the frozen §6 tokens.  Gate mirrors routing_check.py:736
# prereg_committed() (git status --porcelain on the two paths).
# ===========================================================================
RIG_ABS    = os.path.abspath(__file__)                                   # this rig file
RIG_REL    = "certs/z4_capital/z4_ascent_rig.py"
PREREG_REL = "docs/Z4_ASCENT_PREREG_2026-07-06.md"                        # the committed prereg (⚠ AMENDMENT)


def _git_root():
    # foundation/ is the git repo root (verified 2026-07-06: `git rev-parse --show-toplevel`).
    return os.path.abspath(os.path.join(HERE, "..", ".."))


def verdict_gate_committed(paths):
    """GATE (mirror of routing_check.py:736).  The verdict run requires BOTH the rig file AND the
    prereg to be git-tracked and CLEAN.  Uses `git status --porcelain` on the two paths -- ANY output
    ('M' modified / staged / '??' untracked) => DIRTY => REFUSE.  Returns (ok, why).  After this rig is
    edited to add the runner it is DIRTY until the orchestrator commits, so a real --verdict correctly
    refuses until the gate commit lands (the intended hand-off)."""
    root = _git_root()
    abspaths = [os.path.abspath(p) for p in paths]
    for p in abspaths:
        if not os.path.exists(p):
            return False, f"{p} does not exist"
    try:
        pc = subprocess.run(["git", "status", "--porcelain", "--", *abspaths],
                            cwd=root, capture_output=True, text=True)
        if pc.returncode != 0:
            return False, f"git status failed: {pc.stderr.strip()}"
        dirty = pc.stdout.strip()
        if dirty:
            return False, ("rig file + prereg must be COMMITTED CLEAN before the verdict fires; "
                           f"`git status --porcelain` is dirty:\n{dirty}")
    except Exception as e:  # noqa: BLE001
        return False, f"git check raised: {e}"
    return True, "committed clean"


# ---------------------------------------------------------------------------
# SEED DISPATCH -- reuse the competitor-coordinate machinery (task-mandated). ring is the prereg §5
# third initial graph; all three seeds are BELOW-z=4 brackets (no z=4 seeded -> no smuggling).
# ---------------------------------------------------------------------------
def seed_ring(N=24, restart=0):
    """Even-cycle ring seed (bipartite by construction, z_bar=2 -- below every floor, in the
    restoration basin).  Nodes on a 3D circle; edges (i,i+1 mod N); restart rotates the embedding RNG
    so restarts differ.  A below-z=4 bracket seed (prereg §5 'ring')."""
    N = int(N) + (int(N) % 2)                       # force even so the cycle stays 2-colorable
    rng = np.random.default_rng(20000 + int(restart))
    ang = np.linspace(0, TWO_PI, N, endpoint=False)
    pos = np.stack([np.cos(ang), np.sin(ang), 0.05 * rng.standard_normal(N)], axis=1) * 3.0
    edges = set()
    for i in range(N):
        j = (i + 1) % N
        edges.add((min(i, j), max(i, j)))
    color = (np.arange(N) % 2)
    return AscentGraph(pos, edges, color)


def _seed_dispatch(seed_init, restart, target_z=2.0):
    """Return an AscentGraph seed for a grid cell.  srs = the z~3 crystal (deterministic; restart
    varies only the ascent RNG path); random-sparse / ring vary the seed graph per restart too."""
    if seed_init == "srs":
        return seed_srs(L=2)                                          # z~3 crystal (below-z=4 bracket)
    if seed_init in ("random-sparse", "random_sparse", "sparse"):
        return seed_random_sparse(N=20, target_z=target_z, box=3.0, seed=1000 + int(restart))
    if seed_init == "ring":
        return seed_ring(N=24, restart=restart)
    raise ValueError(f"unknown seed-init '{seed_init}' (expected srs / random-sparse / ring)")


# ---------------------------------------------------------------------------
# GRID PLUMBING -- atomic resume-safe checkpoints + a stable per-cell RNG.
# ---------------------------------------------------------------------------
def _cell_key(seed_init, budget_mode, mode, r_local, restart):
    rl = ("%.3g" % float(r_local)).replace(".", "p").replace("-", "m")
    return f"{seed_init}__{budget_mode}__{mode}__rl{rl}__r{restart}"


def _atomic_write_json(path, obj):
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(_json_safe(obj), f, indent=2)
    os.replace(tmp, path)                            # atomic rename on POSIX (resume-safe)


def _stable_rng_seed(*parts):
    """Deterministic 31-bit seed from the cell identity (FNV-1a) so restarts are distinct but the run
    is reproducible on resume."""
    h = 1469598103934665603
    for p in parts:
        for b in str(p).encode():
            h ^= b
            h = (h * 1099511628211) & 0xFFFFFFFFFFFFFFFF
    return int(h % (2**31 - 1))


def _verdict_runtime_projection(cells, obj_seeds, obj_steps, n_propose, n_steps):
    """RUNTIME REALITY-CHECK (task item 5).  Time ONE frozen objective eval at verdict settings on a
    REPRESENTATIVE seed (largest-N across the distinct seed-inits, conservative) and project the whole
    grid.  Objective dominates; checks are microseconds (same premise as _runtime_projection())."""
    reps, seen = [], set()
    for c in cells:
        if c["seed_init"] in seen:
            continue
        seen.add(c["seed_init"])
        reps.append((c["seed_init"], _seed_dispatch(c["seed_init"], c["restart"], c.get("target_z", 2.0))))
    rep_init, rep = max(reps, key=lambda t: t[1].N)
    obj = FrozenObjective(n_seeds=obj_seeds, n_steps=obj_steps, conserve_budget=False)
    s, d = rep.src_dst()
    t0 = time.time()
    obj.chat(s, d, rep.N, rep.z_bar())
    eval_secs = time.time() - t0
    # per run ~ (seed eval) + n_propose evals/step x n_steps  (the n_propose x n_steps term dominates)
    per_run = eval_secs * (1 + n_propose * n_steps)
    total = per_run * len(cells)
    return dict(rep_seed_init=rep_init, rep_seed_N=int(rep.N),
                one_eval_secs=round(eval_secs, 3),
                per_run_secs=round(per_run, 1), per_run_hours=round(per_run / 3600.0, 3),
                n_cells=len(cells), total_hours=round(total / 3600.0, 3),
                note="objective-dominated LOWER bound (per-eval cost grows as the graph densifies).")


# ---------------------------------------------------------------------------
# ADJUDICATION -- the frozen §6 tokens applied over the grid.  Per-cell token comes from the EXISTING
# ascent() terminal logic (referee-fixed, untouched); the grid verdict is the MODAL token mapped to the
# §6 vocabulary, DEGENERATE if the tokens split by init/path (prereg §5 robustness / §6 DEGENERATE).
# ---------------------------------------------------------------------------
def _adjudicate_grid(results, enable_4c, D_ref):
    tokens = [r["token"] for r in results]
    counts = Counter(tokens)
    modal_token, modal_n = counts.most_common(1)[0]

    # per-init modal token + split detection (§6 DEGENERATE: halt depends on init/path/seed)
    inits = sorted(set(r["seed_init"] for r in results))
    init_modal, init_tokens = {}, {}
    for si in inits:
        toks = [r["token"] for r in results if r["seed_init"] == si]
        init_tokens[si] = sorted(set(toks))
        init_modal[si] = Counter(toks).most_common(1)[0][0]
    split_by_init = len(set(init_modal.values())) > 1
    split_by_path = any(len(v) > 1 for v in init_tokens.values())   # restarts/modes disagree within an init

    # z=4 report window (prereg:316 -- a §7-SANCTIONED SCANNED z-value, NOT a wall threshold) + locality
    Z4_LO, Z4_HI = 3.8, 4.2                                         # HALTS-AT-Z4 window, read-out only
    z_binds = [r["terminal_z_bar"] for r in results if r["token"] == "BINDS"]
    binds_z_mean = float(np.mean(z_binds)) if z_binds else None
    r_locals = sorted(set(r["r_local"] for r in results))
    locality_tested = len(r_locals) > 1
    locality_stable = True
    if locality_tested:
        zmap = defaultdict(list)
        for r in results:
            if r["token"] == "BINDS":
                zmap[r["r_local"]].append(r["terminal_z_bar"])
        means = [float(np.mean(v)) for v in zmap.values() if v]
        locality_stable = (len(means) <= 1) or (max(means) - min(means) < 0.5)

    caveats, provisional = [], False
    if split_by_init:
        frozen = "DEGENERATE"
        caveats.append(f"per-init modal tokens disagree {init_modal} -> halt depends on INIT "
                       f"-> not a selection (prereg §6 DEGENERATE).")
    elif modal_token == "BINDS":
        in_window = (binds_z_mean is not None and Z4_LO <= binds_z_mean <= Z4_HI)
        if in_window:
            frozen = "HALTS-AT-Z4-CONSTRAINT-TIGHT"
            if not locality_tested:
                provisional = True
                caveats.append(f"blocker-3: only r_local={r_locals} tested; a z=4 halt must be "
                               f"LOCALITY-STABLE across r_local to COUNT (prereg §7.7). Locality "
                               f"sub-sweep REQUIRED before honouring -> token is PROVISIONAL.")
            elif not locality_stable:
                frozen = "DEGENERATE"
                caveats.append("blocker-3: halt-z is locality-UNSTABLE across r_local "
                               "-> maps to AMBIGUOUS/DEGENERATE (prereg §7.7).")
            if frozen == "HALTS-AT-Z4-CONSTRAINT-TIGHT":
                caveats.append("MANDATORY §7 anti-smuggling audit before this token is honoured "
                               "(prereg §6/§7): a halt-at-4 must name the z-free mechanism.")
        else:
            frozen = "HALTS-ELSEWHERE"
            caveats.append(f"BINDS at z_bar~={binds_z_mean:.2f} (outside the [3.8,4.2] z=4 window) "
                           f"-> the constraint form is right, the value is NOT 4 (prereg §6 "
                           f"HALTS-ELSEWHERE; the pre-derivation expects the z~5 band ceiling).")
    elif modal_token == "RUNS-AWAY":
        frozen = "RUNS-AWAY"
        caveats.append("no direction-relevant wall pressed the accepted trajectory -> the honest "
                       "null; z=4 survives ONLY as the structural floor z>=d+1 (prereg §6 RUNS-AWAY).")
    else:   # AMBIGUOUS / STALLED-INFEASIBLE (folds into AMBIGUOUS, rig:72) -> not a clean selection
        frozen = "DEGENERATE"
        caveats.append(f"modal engine token={modal_token} (STALLED-INFEASIBLE folds into AMBIGUOUS, "
                       f"rig:72) -> the dynamics does not cleanly pin z (prereg §6 DEGENERATE).")
    if split_by_path and frozen != "DEGENERATE":
        caveats.append(f"path caution: within an init, restarts/modes disagree {init_tokens}.")

    grep_ok, _ = grep_no_four_in_constraints()
    caveats.append("anti-smuggling grep-assert (no literal 4 / no 'diamond' in any physics constraint "
                   f"body): {'PASS' if grep_ok else 'FAIL'} (prereg §7 item 1).")
    if enable_4c:
        caveats.append(f"4c ENABLED at D_ref={D_ref:.5f} -> arithmetic ceiling z=D_ref/K_BKT="
                       f"{D_ref / K_BKT:.3f} (NOT a literal 4; the wall is an arithmetic of imports).")
    return dict(frozen_verdict=frozen, provisional=bool(provisional),
                modal_engine_token=modal_token, modal_count=int(modal_n),
                token_counts=dict(counts), per_init_modal=init_modal, per_init_tokens=init_tokens,
                split_by_init=bool(split_by_init), split_by_path=bool(split_by_path),
                binds_z_mean=binds_z_mean, r_locals_tested=r_locals,
                locality_tested=bool(locality_tested), locality_stable=bool(locality_stable),
                caveats=caveats)


def run_verdict(cfg, gated=True):
    """The orchestrator-gated grid ascent + §6 adjudication.  Reuses ascent()/FrozenObjective/
    build_checks VERBATIM; touches no physics and no token logic.  cfg keys: seed_inits, budget_modes,
    modes, restarts, r_locals, enable_4c (float|None), n_steps, n_propose, obj_seeds, obj_steps,
    patience, out_dir, target_z."""
    out_dir = cfg["out_dir"]
    os.makedirs(out_dir, exist_ok=True)
    D_ref = cfg["enable_4c"]
    enable_4c = D_ref is not None

    # ---- build the grid cells (cartesian product; restart index = a distinct RNG path) ----
    cells = []
    for si in cfg["seed_inits"]:
        for bm in cfg["budget_modes"]:
            for md in cfg["modes"]:
                for rl in cfg["r_locals"]:
                    for rs in range(cfg["restarts"]):
                        cells.append(dict(seed_init=si, budget_mode=bm, mode=md,
                                          r_local=float(rl), restart=rs,
                                          target_z=cfg.get("target_z", 2.0)))
    label = "VERDICT-SMOKE (NO gate; NOT the verdict)" if not gated else "FROZEN VERDICT RUN"
    print("=" * 92)
    print(f"A2 TOPOLOGY-ASCENT RIG -- {label}  ({len(cells)} cells)")
    print(f"  objective: Chat=I_phi*rho, leg-1 K=K_BKT={K_BKT:.6f}, D*={D_STAR:.5f}, "
          f"obj_seeds={cfg['obj_seeds']} obj_steps={cfg['obj_steps']}")
    print(f"  grid: seed-init={cfg['seed_inits']} budget={cfg['budget_modes']} mode={cfg['modes']} "
          f"r_local={cfg['r_locals']} restarts={cfg['restarts']}")
    if enable_4c:
        print(f"  4c ceiling: ENABLED at D_ref={D_ref:.5f} -> arithmetic ceiling "
              f"z=D_ref/K_BKT={D_ref / K_BKT:.3f} (read-out, NOT a literal)")
    else:
        print("  4c ceiling: DISABLED (floors-only -> the honest RUNS-AWAY null is reachable)")
    print("=" * 92)

    # ---- RUNTIME REALITY-CHECK (task item 5): time ONE eval, project total BEFORE starting ----
    print("\n[RUNTIME REALITY-CHECK] timing ONE objective eval at verdict settings ...")
    proj = _verdict_runtime_projection(cells, cfg["obj_seeds"], cfg["obj_steps"],
                                       cfg["n_propose"], cfg["n_steps"])
    for k, v in proj.items():
        print(f"    {k}: {v}")
    print(f"  >>> PROJECTED TOTAL GRID WALL TIME: {proj['total_hours']} h  "
          f"({proj['per_run_hours']} h/run x {proj['n_cells']} cells) <<<")
    if proj["total_hours"] > 30.0:
        # The prereg AMENDMENT contains NO runtime/auto-reduction clause (grep-verified 2026-07-06:
        # no 'runtime'/'obj-steps'/'reduce'/'hours' clause in Z4_ASCENT_PREREG_2026-07-06.md).  Per the
        # task's fallback branch: DO NOT auto-reduce -- print the projection LOUDLY and proceed.
        bar = "!" * 88
        print("  " + bar)
        print(f"  !! PROJECTION {proj['total_hours']} h EXCEEDS 30 h.")
        print("  !! The prereg AMENDMENT has NO runtime/auto-reduction clause (verified on disk).")
        print(f"  !! DISCIPLINE: NOT auto-reducing obj-steps; proceeding at obj_steps={cfg['obj_steps']}.")
        print("  " + bar)

    # ---- run the cells (resume-safe: skip completed checkpoints; atomic per-cell writes) ----
    results = []
    for ci, cell in enumerate(cells):
        key = _cell_key(cell["seed_init"], cell["budget_mode"], cell["mode"],
                        cell["r_local"], cell["restart"])
        ckpt = os.path.join(out_dir, f"cell_{key}.json")
        if os.path.exists(ckpt):
            try:
                with open(ckpt) as f:
                    prev = json.load(f)
                if prev.get("token"):
                    print(f"[cell {ci+1}/{len(cells)}] {key}: RESUMED "
                          f"(token={prev['token']} z={prev.get('terminal_z_bar'):.3f})")
                    results.append(prev)
                    continue
            except Exception:
                pass                                                 # unreadable/partial -> recompute
        g0 = _seed_dispatch(cell["seed_init"], cell["restart"], cell["target_z"])
        obj = FrozenObjective(n_seeds=cfg["obj_seeds"], n_steps=cfg["obj_steps"],
                              conserve_budget=(cell["budget_mode"] == "conserve"))
        checks = build_checks(D_ref=(D_ref if enable_4c else None), enable_4c=enable_4c,
                              active=("4a", "4b", "4c", "4d", "struct"))
        rng_seed = _stable_rng_seed(cell["seed_init"], cell["budget_mode"], cell["mode"],
                                    cell["r_local"], cell["restart"])
        out = ascent(g0, obj, checks, n_steps=cfg["n_steps"], n_propose=cfg["n_propose"],
                     r_local=cell["r_local"], mode=cell["mode"], rng_seed=rng_seed,
                     patience=cfg["patience"], verbose=False)
        # compact per-step trajectory (task item 3: z_bar, direction, active-set, mu_top, token)
        traj = [dict(step=r["step"], z_bar=round(r["z_bar"], 4), direction=r["direction"],
                     mu_top=round(r["mu_top"], 6), active_set=r["active_set"],
                     relevant_active=r["relevant_active"]) for r in out["trace"]]
        rec = dict(cell_key=key, seed_init=cell["seed_init"], budget_mode=cell["budget_mode"],
                   mode=cell["mode"], r_local=cell["r_local"], restart=cell["restart"],
                   rng_seed=rng_seed, token=out["token"],
                   seed_z_bar=out["seed_z_bar"], terminal_z_bar=out["terminal_z_bar"],
                   terminal_N=out["terminal_N"], terminal_chat=out["terminal_chat"],
                   terminal_direction=out["terminal_direction"],
                   dChat_dz_terminal=out["dChat_dz_terminal"],
                   mu_top_terminal=out["mu_top_terminal"],
                   feasible_terminal=out["feasible_terminal"],
                   physics_active_terminal=out["physics_active_terminal"],
                   relevant_active_terminal=out["relevant_active_terminal"],
                   incoherence_guard_fired=out["incoherence_guard_fired"],
                   budget_conserved=out["budget_conserved"],
                   n_ascent_steps=out["n_ascent_steps"],
                   enable_4c=enable_4c, D_ref=(D_ref if enable_4c else None),
                   ceiling_z=(D_ref / K_BKT if enable_4c else None),
                   trajectory=traj)
        _atomic_write_json(ckpt, rec)
        print(f"[cell {ci+1}/{len(cells)}] {key}: token={out['token']} "
              f"z {out['seed_z_bar']:.2f}->{out['terminal_z_bar']:.2f} dir={out['terminal_direction']} "
              f"mu_top={out['mu_top_terminal']:.4f} rel_active={out['relevant_active_terminal']} "
              f"guard={out['incoherence_guard_fired']}")
        results.append(rec)

    # ---- adjudicate the frozen §6 tokens over the grid ----
    adj = _adjudicate_grid(results, enable_4c, D_ref)

    # ---- per-cell table + FROZEN VERDICT block (verbatim-style, like the other rig verdicts) ----
    print("\n" + "=" * 92)
    print("PER-CELL TABLE (per-cell token = the EXISTING ascent() terminal logic, untouched)")
    print("  %-44s %-18s %7s %7s %5s %9s %6s" %
          ("cell", "token", "seed_z", "term_z", "dir", "mu_top", "guard"))
    for r in results:
        print("  %-44s %-18s %7.2f %7.2f %5s %9.4f %6s" % (
            r["cell_key"], r["token"], r["seed_z_bar"], r["terminal_z_bar"],
            r["terminal_direction"], r["mu_top_terminal"], r["incoherence_guard_fired"]))
    print("-" * 92)
    print(f"  token counts: {adj['token_counts']}   MODAL engine token: {adj['modal_engine_token']} "
          f"(x{adj['modal_count']})")
    print(f"  per-init modal: {adj['per_init_modal']}   split_by_init={adj['split_by_init']}  "
          f"split_by_path={adj['split_by_path']}")
    print(f"  r_local tested: {adj['r_locals_tested']}   locality_tested={adj['locality_tested']}  "
          f"locality_stable={adj['locality_stable']}")
    for cv in adj["caveats"]:
        print(f"  CAVEAT: {cv}")
    print("=" * 92)
    tok = adj["frozen_verdict"] + ("  [PROVISIONAL]" if adj["provisional"] else "")
    print(f"FROZEN VERDICT: {tok}")
    print("=" * 92)

    grid_out = dict(mode=("verdict-smoke" if not gated else "verdict"), n_cells=len(cells),
                    cfg={k: cfg[k] for k in ("seed_inits", "budget_modes", "modes", "restarts",
                         "r_locals", "n_steps", "n_propose", "obj_seeds", "obj_steps", "patience")},
                    enable_4c=enable_4c, D_ref=(D_ref if enable_4c else None),
                    frozen=dict(K_BKT=K_BKT, D_star=D_STAR, d=D_SPATIAL),
                    runtime_projection=proj, per_cell=results, adjudication=adj)
    _atomic_write_json(os.path.join(out_dir, "z4_ascent_verdict_result.json"), grid_out)
    print(f"\nwrote {os.path.join(out_dir, 'z4_ascent_verdict_result.json')}")
    return adj["frozen_verdict"]


def main():
    ap = argparse.ArgumentParser(description="A2 topology-ascent rig (build+smoke + gated verdict runner).")
    ap.add_argument("--smoke", action="store_true",
                    help="run the smoke arms a/b/c/d + unit/grep tests (default)")
    ap.add_argument("--time-one-eval", action="store_true",
                    help="wall-time of one frozen objective evaluation at verdict settings")
    ap.add_argument("--verdict", action="store_true",
                    help="[ORCHESTRATOR-GATED] fire the verdict grid (requires --confirm-verdict + git-clean)")
    ap.add_argument("--confirm-verdict", action="store_true",
                    help="acknowledge the gate; still requires rig+prereg COMMITTED CLEAN")
    ap.add_argument("--verdict-smoke", action="store_true",
                    help="run the verdict RUNNER end-to-end on 2 tiny cells (NO git gate; NOT the verdict)")
    # grid flags (comma-lists accepted VERBATIM from the launch command)
    ap.add_argument("--out-dir", default="verdict_ascent_run")
    ap.add_argument("--seed-init", default="srs,random-sparse", help="comma-list: srs / random-sparse / ring")
    ap.add_argument("--budget-mode", default="static,conserve", help="comma-list: static / conserve")
    ap.add_argument("--mode", default="annealed", help="comma-list: greedy / annealed")
    ap.add_argument("--restarts", type=int, default=2)
    ap.add_argument("--r-local", default="5", help="comma-list of locality radii (blocker-3 arm)")
    ap.add_argument("--enable-4c", default=None,
                    help="D_ref for the 4c band ceiling: a float ENABLES 4c at that D_ref; "
                         "omit / non-float (e.g. FROZEN_PENDING_A1) leaves it DISABLED (floors-only)")
    ap.add_argument("--n-steps", type=int, default=200)
    ap.add_argument("--n-propose", type=int, default=8)
    ap.add_argument("--obj-seeds", type=int, default=4)
    ap.add_argument("--obj-steps", type=int, default=20000)
    ap.add_argument("--patience", type=int, default=8)
    args, _ = ap.parse_known_args()

    def _parse_enable_4c(v):
        if v is None:
            return None
        try:
            f = float(v)
            return f if f > 0.0 else None
        except (TypeError, ValueError):
            return None                              # sentinel (FROZEN_PENDING_A1 / off) => disabled
    def _floats(s):
        return [float(x) for x in str(s).split(",") if x.strip()]
    def _strs(s):
        return [x.strip() for x in str(s).split(",") if x.strip()]
    def _out_dir(d):
        return d if os.path.isabs(d) else os.path.join(HERE, d)

    # --- VERDICT-SMOKE: exercise the FULL runner path (grid/checkpoint/adjudication) tiny, NO gate ---
    if args.verdict_smoke:
        # 2 cells (random-sparse x 2 restarts), tiny objective; ascent budget mirrors smoke ARM b
        # (n_steps=60/n_propose=12/r_local=5) so the floors-only default restores + RUNS-AWAY cleanly.
        cfg = dict(seed_inits=["random-sparse"], budget_modes=["static"], modes=["greedy"],
                   restarts=2, r_locals=[5.0], enable_4c=None,
                   n_steps=60, n_propose=12, obj_seeds=1, obj_steps=200, patience=8,
                   out_dir=_out_dir("verdict_smoke_run"), target_z=2.0)
        run_verdict(cfg, gated=False)
        return

    # --- THE GATED VERDICT (mirrors routing_check.py:main) ---
    if args.verdict:
        if not args.confirm_verdict:
            sys.stderr.write(
                "VERDICT RUN GATED: pass --confirm-verdict AND commit the rig file + prereg CLEAN.\n"
                f"  rig:    {RIG_REL}\n  prereg: {PREREG_REL}\n"
                "  (--verdict-smoke runs the runner tiny with NO gate.)\n")
            sys.exit(2)
        ok, why = verdict_gate_committed([RIG_ABS, os.path.join(_git_root(), PREREG_REL)])
        if not ok:
            sys.stderr.write(f"VERDICT RUN GATED: {why}\n")
            sys.exit(2)
        cfg = dict(seed_inits=_strs(args.seed_init), budget_modes=_strs(args.budget_mode),
                   modes=_strs(args.mode), restarts=int(args.restarts),
                   r_locals=_floats(args.r_local), enable_4c=_parse_enable_4c(args.enable_4c),
                   n_steps=int(args.n_steps), n_propose=int(args.n_propose),
                   obj_seeds=int(args.obj_seeds), obj_steps=int(args.obj_steps),
                   patience=int(args.patience), out_dir=_out_dir(args.out_dir), target_z=2.0)
        run_verdict(cfg, gated=True)
        return

    if args.time_one_eval:
        print(json.dumps(_runtime_projection(), indent=2))
        return
    ok = smoke()
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
