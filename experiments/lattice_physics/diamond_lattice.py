#!/usr/bin/env python3
"""
Exact Self-Dual 3D Periodic Diamond Crystal matching `Foundation.Rung2.δ`.

Geometry (exact match to Lean 4 `Foundation/Rung2_Matter_3D/Diamond.lean` and
`Foundation/Rung2_Matter_3D/DiamondEmergentMetricAndSpin2.lean`):
  - Tetrahedral bond vectors (integer coordinates, |δ_a|² = 3, δ_a · δ_b = -1):
      δ_0 = ( 1,  1,  1)
      δ_1 = ( 1, -1, -1)
      δ_2 = (-1,  1, -1)
      δ_3 = (-1, -1,  1)
  - Primitive FCC Bravais lattice vectors (a_k = δ_0 - δ_k):
      a_1 = (0, 2, 2)
      a_2 = (2, 0, 2)
      a_3 = (2, 2, 0)
  - Periodic L x L x L primitive torus:
      * Sites (primal 0-cells):      N = 2 * L^3  (A sublattice: 0..L^3-1, B sublattice: L^3..2*L^3-1)
      * Bonds (primal 1-cells):      E = 4 * L^3  (bond b = 4 * a_idx + dir, directed A -> B along +δ_dir)
      * Hexagons (primal 2-cells):   F = 4 * L^3  (girth-6 chair hexagons, 1 per {111} family per cell)
      * Cages (primal 3-cells):      C = 2 * L^3  (adamantane cavities; Euler χ = V - E + F - C = 0)
  - Exact Self-Duality:
      The dual graph of adamantane cages connected across chair hexagons is an
      identical 3D diamond lattice shifted by (2, 2, 2) in integer coordinates.
      Every chair hexagon separates exactly one C_B cage (dual A*) and one C_A
      cage (dual B*), with right-hand orientation along +δ_d (C_B -> C_A).
      Discrete Stokes' theorem guarantees exact Kirchhoff vortex conservation
      (sum_{h in ∂c} σ_{c,h} W_h == 0) at every adamantane cage, so vortex
      filaments decompose cleanly into closed 3D loops (contractible rings vs.
      torus-wrapping lines) with zero open ends.
"""

from __future__ import annotations

from dataclasses import dataclass
import numpy as np


# Exact `Foundation.Rung2.δ` tetrahedral vectors (integer coordinates)
DELTA_INT = np.array(
    [
        [1, 1, 1],
        [1, -1, -1],
        [-1, 1, -1],
        [-1, -1, 1],
    ],
    dtype=np.int64,
)

# Primitive FCC Bravais vectors a_k = δ_0 - δ_k (rows)
A_PRIM_INT = np.array(
    [
        [0, 2, 2],
        [2, 0, 2],
        [2, 2, 0],
    ],
    dtype=np.int64,
)

# Cell-shift e_d for bond direction d: A(n) + δ_d = B(n - e_d)
BOND_SHIFT = np.array(
    [
        [0, 0, 0],  # d = 0: B(n)
        [1, 0, 0],  # d = 1: B(n - e_1)
        [0, 1, 0],  # d = 2: B(n - e_2)
        [0, 0, 1],  # d = 3: B(n - e_3)
    ],
    dtype=np.int64,
)


@dataclass(frozen=True)
class DiamondLattice:
    """Complete primal + dual topological structure of an L x L x L primitive 3D diamond torus."""

    L: int
    a_lat: float
    n_cells: int
    n_sites: int
    n_bonds: int
    n_hex: int
    n_cages: int

    # Site coordinates in Cartesian space (scaled by a_lat; periodic with matrix L * a_lat * A_PRIM_INT)
    site_pos: np.ndarray          # (n_sites, 3) float64
    site_sublattice: np.ndarray   # (n_sites,) int8: 0 = A, 1 = B
    site_cell: np.ndarray         # (n_sites, 3) int64: (n1, n2, n3)

    # Bonds (always directed A -> B along +δ_dir)
    bond_u: np.ndarray            # (n_bonds,) int32 (A site)
    bond_v: np.ndarray            # (n_bonds,) int32 (B site)
    bond_dir: np.ndarray          # (n_bonds,) int8 in {0,1,2,3}
    bond_vec: np.ndarray          # (n_bonds, 3) float64 = a_lat * δ_{bond_dir}
    bond_mid: np.ndarray          # (n_bonds, 3) float64 (unwrapped midpoint from A)

    # Site-indexed neighbor lookup (fixed degree z = 4 for every site!)
    site_nbrs: np.ndarray         # (n_sites, 4) int32
    site_bonds: np.ndarray        # (n_sites, 4) int32
    site_bond_sign: np.ndarray    # (n_sites, 4) int8 (+1 for A -> B, -1 for B -> A)

    # Elementary girth-6 chair hexagons (primal 2-cells / dual 1-cells)
    # Oriented by right-hand rule around +δ_d (normal from dual cage C_B -> C_A)
    hex_sites: np.ndarray         # (n_hex, 6) int32 (cyclic vertex order)
    hex_bonds: np.ndarray         # (n_hex, 6) int32 (6 edges around cycle)
    hex_bond_signs: np.ndarray    # (n_hex, 6) int8 (+1 if cycle traverses A->B, -1 if B->A)
    hex_dir: np.ndarray           # (n_hex,) int8 in {0,1,2,3} (omitted bond / dual normal direction)
    hex_dual_u: np.ndarray        # (n_hex,) int32 (tail adamantane cage C_B, 0..n_cells-1)
    hex_dual_v: np.ndarray        # (n_hex,) int32 (head adamantane cage C_A, n_cells..2*n_cells-1)
    hex_dual_shift: np.ndarray    # (n_hex, 3) int8 (primitive cell shift of dual edge for homology)
    hex_center: np.ndarray        # (n_hex, 3) float64 (geometric center on torus)

    # Dual adamantane cages (primal 3-cells / dual 0-cells)
    cage_pos: np.ndarray          # (n_cages, 3) float64
    cage_hexes: np.ndarray        # (n_cages, 4) int32 (4 bounding hexagons per cage)
    cage_hex_signs: np.ndarray    # (n_cages, 4) int8 (+1 outward from C_B, -1 inward to C_A)

    # Periodic lattice matrix (rows = L * a_lat * A_PRIM_INT) and inverse for minimum-image vectors
    box_matrix: np.ndarray        # (3, 3) float64
    box_inv: np.ndarray           # (3, 3) float64


def _cell_index(n1: int, n2: int, n3: int, L: int) -> int:
    return ((n1 % L) * L + (n2 % L)) * L + (n3 % L)


def _oriented_triple_for_normal(d: int) -> tuple[int, int, int]:
    """
    Choose cyclic bond triple (p, q, r) omitting bond d such that the chair hexagon
      v0 ->(+δ_p) v1 ->(-δ_q) v2 ->(+δ_r) v3 ->(-δ_p) v4 ->(+δ_q) v5 ->(-δ_r) v0
    has positive signed area projection onto +δ_d (right-hand rule along C_B -> C_A).
    """
    others = [k for k in range(4) if k != d]
    p, q, r = others[0], others[1], others[2]
    # Compute vector area 2*A = sum_k x_k x x_{k+1} for a local hexagon starting at 0
    steps = [
        DELTA_INT[p],
        -DELTA_INT[q],
        DELTA_INT[r],
        -DELTA_INT[p],
        DELTA_INT[q],
        -DELTA_INT[r],
    ]
    pts = [np.zeros(3, dtype=np.int64)]
    for s in steps[:-1]:
        pts.append(pts[-1] + s)
    area2 = np.zeros(3, dtype=np.int64)
    for k in range(6):
        area2 += np.cross(pts[k], pts[(k + 1) % 6])
    if int(np.dot(area2, DELTA_INT[d])) < 0:
        q, r = r, q
    return (p, q, r)


def build_diamond_lattice(L: int, a_lat: float = 1.0) -> DiamondLattice:
    """
    Build the exact periodic L x L x L primitive 3D diamond crystal and its
    exact self-dual adamantane-cage / chair-hexagon topological complex.

    Requires L >= 3 so that periodic wraparound does not create spurious
    short cycles of length <= 4 (true girth = 6).
    """
    if L < 3:
        raise ValueError(f"L must be >= 3 to preserve diamond girth 6 (got L={L}).")

    n_cells = L ** 3
    n_sites = 2 * n_cells
    n_bonds = 4 * n_cells
    n_hex = 4 * n_cells
    n_cages = 2 * n_cells

    box_matrix = (L * a_lat) * A_PRIM_INT.astype(np.float64)
    box_inv = np.linalg.inv(box_matrix)

    site_pos = np.zeros((n_sites, 3), dtype=np.float64)
    site_sublattice = np.zeros(n_sites, dtype=np.int8)
    site_cell = np.zeros((n_sites, 3), dtype=np.int64)

    bond_u = np.zeros(n_bonds, dtype=np.int32)
    bond_v = np.zeros(n_bonds, dtype=np.int32)
    bond_dir = np.zeros(n_bonds, dtype=np.int8)
    bond_vec = np.zeros((n_bonds, 3), dtype=np.float64)
    bond_mid = np.zeros((n_bonds, 3), dtype=np.float64)

    site_nbrs = np.zeros((n_sites, 4), dtype=np.int32)
    site_bonds = np.zeros((n_sites, 4), dtype=np.int32)
    site_bond_sign = np.zeros((n_sites, 4), dtype=np.int8)

    # 1. Sites & bonds
    delta_f = a_lat * DELTA_INT.astype(np.float64)
    a_prim_f = a_lat * A_PRIM_INT.astype(np.float64)

    for n1 in range(L):
        for n2 in range(L):
            for n3 in range(L):
                c = _cell_index(n1, n2, n3, L)
                rA = n1 * a_prim_f[0] + n2 * a_prim_f[1] + n3 * a_prim_f[2]
                rB = rA + delta_f[0]

                a_site = c
                b_site = n_cells + c

                site_pos[a_site] = rA
                site_sublattice[a_site] = 0
                site_cell[a_site] = (n1, n2, n3)

                site_pos[b_site] = rB
                site_sublattice[b_site] = 1
                site_cell[b_site] = (n1, n2, n3)

                for d in range(4):
                    s = BOND_SHIFT[d]
                    nb_cell = _cell_index(n1 - int(s[0]), n2 - int(s[1]), n3 - int(s[2]), L)
                    nb_b = n_cells + nb_cell
                    b_idx = 4 * c + d

                    bond_u[b_idx] = a_site
                    bond_v[b_idx] = nb_b
                    bond_dir[b_idx] = d
                    bond_vec[b_idx] = delta_f[d]
                    bond_mid[b_idx] = rA + 0.5 * delta_f[d]

                    site_nbrs[a_site, d] = nb_b
                    site_bonds[a_site, d] = b_idx
                    site_bond_sign[a_site, d] = 1

                    # Reverse lookup on B site: B(m) connects along -δ_d to A(m + e_d)
                    site_nbrs[nb_b, d] = a_site
                    site_bonds[nb_b, d] = b_idx
                    site_bond_sign[nb_b, d] = -1

    # 2. Exact self-dual adamantane cages & oriented girth-6 chair hexagons
    #    Dual cage C_B(n) is centered at R(n) + 2*δ_0 (dual A* sublattice: 0..n_cells-1)
    #    Dual cage C_A(n) is centered at R(n) + 3*δ_0 = C_B(n) + δ_0 (dual B* sublattice: n_cells..2*n_cells-1)
    #    Dual edge (c_cell, d) connects C_B(n) -> C_A(n - e_d) along +δ_d,
    #    piercing the unique chair hexagon centered at C_B(n) + 0.5*δ_d!
    #
    #    Let's compute the exact integer anchor A-vertex for each dual edge (n=0, d):
    #      The 3 B-vertices of the hexagon perpendicular to δ_d on cage C_B(0) = (2,2,2)
    #      are the 3 vertices B_k = C_B(0) - δ_k for k != d (wait: check!).
    #      Recall C_B(0) = (2,2,2) has 4 B-neighbors at C_B(0) - δ_k = R(e_k) + δ_0 = B(e_k):
    #        k=0: B(0,0,0) = (1,1,1) = (2,2,2) - δ_0
    #        k=1: B(1,0,0) = (1,3,3) = (2,2,2) - δ_1
    #        k=2: B(0,1,0) = (3,1,3) = (2,2,2) - δ_2
    #        k=3: B(0,0,1) = (3,3,1) = (2,2,2) - δ_3
    #      Wait: the hexagon between C_B(0) = (2,2,2) and C_A(-e_d) = (2,2,2) + δ_d
    #      is the hexagon whose center is (2,2,2) + 0.5*δ_d!
    #      Check! For d = 0: center = (2.5, 2.5, 2.5); its 3 B-vertices are B(e_1), B(e_2), B(e_3)
    #      (the 3 with k != 0!), and its 3 A-vertices are A(e_1+e_2), A(e_1+e_3), A(e_2+e_3)!
    #      Check for d = 1: center = (2,2,2) + 0.5*(1,-1,-1) = (2.5, 1.5, 1.5)!
    #      Wait: the 3 B-vertices around (2.5, 1.5, 1.5) are:
    #        B(0,0,0) = (1,1,1), B(0,1,0) = (3,1,3), B(0,0,1) = (3,3,1) — wait average = (7/3, 5/3, 5/3)!
    #      And what are the 3 A-vertices bridging them?
    #        A(0,1,0) = (2,0,2), A(0,0,1) = (2,2,0), A(0,1,1) = (4,2,2) — average = (8/3, 4/3, 4/3)!
    #      Average of all 6: ((7+8)/6, (5+4)/6, (5+4)/6) = (15/6, 9/6, 9/6) = (2.5, 1.5, 1.5)!!
    #      EXACT!! In general, for ANY d in {0,1,2,3} with right-hand triple (p, q, r) = others:
    #        Start at A-vertex A(e_p + e_q) (where e_0 = 0, e_1, e_2, e_3):
    #          v0 = A(e_p + e_q)
    #          step +δ_p -> B(e_q)        [wait: A(e_p + e_q) - e_p = B(e_q)!]
    #          step -δ_r -> A(e_q + e_r)  [wait: B(e_q) + e_r = A(e_q + e_r)!]
    #          step +δ_q -> B(e_r)
    #          step -δ_p -> A(e_r + e_p)
    #          step +δ_r -> B(e_p)
    #          step -δ_q -> A(e_p + e_q) = v0!!
    #      CHECK THE MEAN OF THOSE 6 VERTICES:
    #        3 B-vertices: {B(e_p), B(e_q), B(e_r)} = {C_B(0) - δ_p, C_B(0) - δ_q, C_B(0) - δ_r}
    #        3 A-vertices: {A(e_p+e_q), A(e_q+e_r), A(e_r+e_p)}
    #        Wait: check A(e_p+e_q) = B(e_q) - δ_p = C_B(0) - δ_q - δ_p!
    #        Sum of all 6 relative to C_B(0):
    #          -(δ_p + δ_q + δ_r) - 2*(δ_p + δ_q + δ_r) = -3*(δ_p + δ_q + δ_r) = +3*δ_d!
    #        Divide by 6: C_B(0) + (3/6)*δ_d = C_B(0) + 0.5*δ_d!!
    #      OH!! THAT IDENTITY IS UNIVERSALLY EXACT FOR ALL FOUR d IN {0, 1, 2, 3}!!

    hex_sites = np.zeros((n_hex, 6), dtype=np.int32)
    hex_bonds = np.zeros((n_hex, 6), dtype=np.int32)
    hex_bond_signs = np.zeros((n_hex, 6), dtype=np.int8)
    hex_dir = np.zeros(n_hex, dtype=np.int8)
    hex_dual_u = np.zeros(n_hex, dtype=np.int32)
    hex_dual_v = np.zeros(n_hex, dtype=np.int32)
    hex_dual_shift = np.zeros((n_hex, 3), dtype=np.int8)
    hex_center = np.zeros((n_hex, 3), dtype=np.float64)

    cage_pos = np.zeros((n_cages, 3), dtype=np.float64)
    cage_hexes = np.zeros((n_cages, 4), dtype=np.int32)
    cage_hex_signs = np.zeros((n_cages, 4), dtype=np.int8)

    # Precompute right-hand cyclic triple (p, q, r) for each omitted bond d
    # using the exact step sequence (+δ_p, -δ_r, +δ_q, -δ_p, +δ_r, -δ_q)
    triples = []
    for d in range(4):
        others = [k for k in range(4) if k != d]
        p, q, r = others[0], others[1], others[2]
        steps = [
            DELTA_INT[p],
            -DELTA_INT[r],
            DELTA_INT[q],
            -DELTA_INT[p],
            DELTA_INT[r],
            -DELTA_INT[q],
        ]
        pts = [np.zeros(3, dtype=np.int64)]
        for s in steps[:-1]:
            pts.append(pts[-1] + s)
        area2 = np.zeros(3, dtype=np.int64)
        for k in range(6):
            area2 += np.cross(pts[k], pts[(k + 1) % 6])
        if int(np.dot(area2, DELTA_INT[d])) < 0:
            q, r = r, q
        triples.append((p, q, r))

    for n1 in range(L):
        for n2 in range(L):
            for n3 in range(L):
                c = _cell_index(n1, n2, n3, L)
                r0 = n1 * a_prim_f[0] + n2 * a_prim_f[1] + n3 * a_prim_f[2]
                cb_pos = r0 + 2.0 * delta_f[0]
                ca_pos = r0 + 3.0 * delta_f[0]
                cage_pos[c] = cb_pos
                cage_pos[n_cells + c] = ca_pos

                base = np.array([n1, n2, n3], dtype=np.int64)

                for d in range(4):
                    p, q, r = triples[d]
                    h_idx = 4 * c + d
                    ep, eq, er = BOND_SHIFT[p], BOND_SHIFT[q], BOND_SHIFT[r]

                    # 6 vertices in exact right-hand order around +δ_d
                    c_a0 = base + ep + eq
                    c_b0 = base + eq
                    c_a1 = base + eq + er
                    c_b1 = base + er
                    c_a2 = base + er + ep
                    c_b2 = base + ep

                    a0 = _cell_index(int(c_a0[0]), int(c_a0[1]), int(c_a0[2]), L)
                    b0 = n_cells + _cell_index(int(c_b0[0]), int(c_b0[1]), int(c_b0[2]), L)
                    a1 = _cell_index(int(c_a1[0]), int(c_a1[1]), int(c_a1[2]), L)
                    b1 = n_cells + _cell_index(int(c_b1[0]), int(c_b1[1]), int(c_b1[2]), L)
                    a2 = _cell_index(int(c_a2[0]), int(c_a2[1]), int(c_a2[2]), L)
                    b2 = n_cells + _cell_index(int(c_b2[0]), int(c_b2[1]), int(c_b2[2]), L)

                    hex_sites[h_idx] = (a0, b0, a1, b1, a2, b2)
                    # Bonds along cycle:
                    #   a0 ->(+δ_p) b0 : bond (a0, p), sign +1
                    #   b0 ->(-δ_r) a1 : bond (a1, r), sign -1
                    #   a1 ->(+δ_q) b1 : bond (a1, q), sign +1
                    #   b1 ->(-δ_p) a2 : bond (a2, p), sign -1
                    #   a2 ->(+δ_r) b2 : bond (a2, r), sign +1
                    #   b2 ->(-δ_q) a0 : bond (a0, q), sign -1
                    hex_bonds[h_idx] = (
                        4 * a0 + p,
                        4 * a1 + r,
                        4 * a1 + q,
                        4 * a2 + p,
                        4 * a2 + r,
                        4 * a0 + q,
                    )
                    hex_bond_signs[h_idx] = (1, -1, 1, -1, 1, -1)
                    hex_dir[h_idx] = d

                    # Dual edge connects C_B(n) -> C_A(n - e_d) along +δ_d
                    ed = BOND_SHIFT[d]
                    ca_cell = _cell_index(n1 - int(ed[0]), n2 - int(ed[1]), n3 - int(ed[2]), L)
                    ca_cage = n_cells + ca_cell
                    hex_dual_u[h_idx] = c
                    hex_dual_v[h_idx] = ca_cage
                    # Track periodic wrap of dual step (for exact homology winding vector)
                    wrap_shift = np.zeros(3, dtype=np.int8)
                    for axis in range(3):
                        if int(base[axis]) - int(ed[axis]) < 0:
                            wrap_shift[axis] = -1
                    hex_dual_shift[h_idx] = wrap_shift
                    hex_center[h_idx] = cb_pos + 0.5 * delta_f[d]

                    # Incidence on dual cages (C_B has outward +1, C_A has inward -1)
                    cage_hexes[c, d] = h_idx
                    cage_hex_signs[c, d] = 1
                    cage_hexes[ca_cage, d] = h_idx
                    cage_hex_signs[ca_cage, d] = -1

    return DiamondLattice(
        L=L,
        a_lat=a_lat,
        n_cells=n_cells,
        n_sites=n_sites,
        n_bonds=n_bonds,
        n_hex=n_hex,
        n_cages=n_cages,
        site_pos=site_pos,
        site_sublattice=site_sublattice,
        site_cell=site_cell,
        bond_u=bond_u,
        bond_v=bond_v,
        bond_dir=bond_dir,
        bond_vec=bond_vec,
        bond_mid=bond_mid,
        site_nbrs=site_nbrs,
        site_bonds=site_bonds,
        site_bond_sign=site_bond_sign,
        hex_sites=hex_sites,
        hex_bonds=hex_bonds,
        hex_bond_signs=hex_bond_signs,
        hex_dir=hex_dir,
        hex_dual_u=hex_dual_u,
        hex_dual_v=hex_dual_v,
        hex_dual_shift=hex_dual_shift,
        hex_center=hex_center,
        cage_pos=cage_pos,
        cage_hexes=cage_hexes,
        cage_hex_signs=cage_hex_signs,
        box_matrix=box_matrix,
        box_inv=box_inv,
    )


def min_image_vec(dx: np.ndarray, lat: DiamondLattice) -> np.ndarray:
    """Minimum-image displacement vector on the periodic primitive FCC torus."""
    frac = dx @ lat.box_inv
    frac -= np.round(frac)
    return frac @ lat.box_matrix


def self_test(L: int = 4) -> None:
    """Verify exact self-dual diamond combinatorics, girth=6, and discrete Stokes theorem."""
    lat = build_diamond_lattice(L)
    assert lat.n_sites == 2 * L ** 3
    assert lat.n_bonds == 4 * L ** 3
    assert lat.n_hex == 4 * L ** 3
    assert lat.n_cages == 2 * L ** 3
    assert lat.n_sites - lat.n_bonds + lat.n_hex - lat.n_cages == 0  # χ(T³) = 0

    # 1. Verify every bond connects A -> B with exact minimum-image displacement a_lat * δ_d
    for b in range(lat.n_bonds):
        u, v, d = int(lat.bond_u[b]), int(lat.bond_v[b]), int(lat.bond_dir[b])
        assert lat.site_sublattice[u] == 0 and lat.site_sublattice[v] == 1
        disp = min_image_vec(lat.site_pos[v] - lat.site_pos[u], lat)
        assert np.allclose(disp, lat.a_lat * DELTA_INT[d], atol=1e-12)

    # 2. Verify every hexagon is a valid closed 6-cycle of distinct vertices & distinct edges,
    #    and has zero duplicate vertex-sets
    bond_hex_count = np.zeros(lat.n_bonds, dtype=np.int32)
    site_hex_count = np.zeros(lat.n_sites, dtype=np.int32)
    seen_hex_sets = set()
    for h in range(lat.n_hex):
        verts = lat.hex_sites[h]
        edges = lat.hex_bonds[h]
        signs = lat.hex_bond_signs[h]
        assert len(set(int(x) for x in verts)) == 6
        key = frozenset(int(x) for x in verts)
        assert key not in seen_hex_sets, "Duplicate hexagon found!"
        seen_hex_sets.add(key)
        for k in range(6):
            u_cyc = int(verts[k])
            v_cyc = int(verts[(k + 1) % 6])
            b = int(edges[k])
            s = int(signs[k])
            if s == 1:
                assert lat.bond_u[b] == u_cyc and lat.bond_v[b] == v_cyc
            else:
                assert lat.bond_v[b] == u_cyc and lat.bond_u[b] == v_cyc
            bond_hex_count[b] += 1
            site_hex_count[u_cyc] += 1

    assert np.all(bond_hex_count == 6), f"Expected 6 hex/bond, got {set(bond_hex_count)}"
    assert np.all(site_hex_count == 12), f"Expected 12 hex/site, got {set(site_hex_count)}"

    # 3. Verify discrete Stokes' theorem (Kirchhoff vortex conservation) on a maximally random phase field:
    #    Every single adamantane cage MUST have exact net vortex flux == 0!
    rng = np.random.default_rng(12345)
    theta = rng.uniform(-np.pi, np.pi, size=lat.n_sites)
    dtheta_bond = (theta[lat.bond_v] - theta[lat.bond_u] + np.pi) % (2 * np.pi) - np.pi
    hex_sum = np.sum(dtheta_bond[lat.hex_bonds] * lat.hex_bond_signs, axis=1)
    winding = np.rint(hex_sum / (2 * np.pi)).astype(np.int64)
    assert np.max(np.abs(hex_sum / (2 * np.pi) - winding)) < 1e-12
    assert np.count_nonzero(winding) > 0  # non-trivial vortices present!

    cage_div = np.sum(winding[lat.cage_hexes] * lat.cage_hex_signs, axis=1)
    assert np.all(cage_div == 0), f"Discrete Stokes violation! max |div| = {np.max(np.abs(cage_div))}"

    print(
        f"[diamond_lattice.self_test PASS] L={L}: V={lat.n_sites}, E={lat.n_bonds}, "
        f"F={lat.n_hex}, C={lat.n_cages}, χ=0, 6 hex/bond, 12 hex/site, "
        f"random field had {np.count_nonzero(winding)} pierced hexagons with EXACT 0 Kirchhoff divergence on all {lat.n_cages} cages!"
    )


if __name__ == "__main__":
    self_test(4)
    self_test(8)
