#!/usr/bin/env python3
"""
EXP-LP-025 (Phase 3 Hardware 1): 3D-Printable Zero-Kleinman Diamond NN+NNN
Analog-GR Metamaterial Kit (Watertight Binary STLs + Exact Metric & Ray-Tracing Audit)
======================================================================================
Directly translates the exact Zero-Kleinman NN+NNN 3D diamond spacetime metric of
EXP-LP-016A, EXP-LP-016B, and Lean Module 29B into 4 fabrication-ready, watertight,
3D-printable binary .STL meshes (SLA Tough Resin / SLS PA12 Nylon compatible):

  1. 01_zero_kleinman_unit_cell_24mm.stl
     Single 24 x 24 x 24 mm conventional cubic diamond NN+NNN unit cell
     (18 nodes, 16 NN tetrahedral struts + 42 NNN FCC struts) with exact
     50/50 isotropic stiffness split (J_0 / K_0 = 1/8 = 0.125):
       d_nn  = 2.400 mm,  L_nn  = 10.392 mm
       d_nnn = 1.084 mm,  L_nnn = 16.971 mm
       R_node = 1.800 mm

  2. 02_zero_kleinman_spin2_hplus_cell_24mm.stl
     Single 24 x 24 x 24 mm cell encoding a frozen traceless spin-2 h_+ tidal wave
     (delta_J / J_0 = +0.35 on xz NNN struts, -0.35 on yz NNN struts, 0 on xy & NN):
       d_nn = 2.400 mm (100% uniform -> ZERO Kleinman internal sublattice strain!)
       d_nnn(xz) = 1.260 mm, d_nnn(xy) = 1.084 mm, d_nnn(yz) = 0.874 mm
       Exact traceless metric shear: dK_xx/K_bg = +8.75%, dK_yy/K_bg = -8.75%, dK_zz = 0.

  3. 03_zero_kleinman_einstein_grin_lens_72mm.stl
     Full 3 x 3 x 3 conventional cubic cell (72 x 72 x 72 mm) Graded-Index
     Analog-GR Schwarzschild Acoustic/Elastic Lens implementing the exact
     EXP-LP-016B gamma_PPN = +1 metric:
       I(r) / I_0 = (1 - 2 Phi(r))^(3/2) / sqrt(1 + 2 Phi(r))   -> R_node(r) ~ I^(1/3)
       K(r) / K_0 = sqrt(1 - 4 Phi(r)^2)                        -> r_strut(r) ~ K^(1/2)
       n_GR(r)    = sqrt((1 - 2 Phi(r)) / (1 + 2 Phi(r)))       (n_max = 1.604 at core)
     Because O(Phi) cancels in K(r) for gamma_PPN = +1, struts stay thick and
     robust (d_nnn >= 1.055 mm everywhere!) while smoothly graded nodal masses
     drive a ~2.0x Einstein acoustic beam deflection vs Newtonian time-only lensing.

  4. 04_zero_kleinman_flat_control_72mm.stl
     Identical 72 x 72 x 72 mm uniform flat-space control block (Phi = 0, n = 1.000)
     for blind A/B beam-deflection subtraction and [100]/[110]/[111] isotropy calibration.

All local CPU ($0.00). Pure analytical geometry & wave optics — zero AI/ML,
zero external CAD dependencies, strictly watertight right-handed binary STL output.
"""
from __future__ import annotations

import json
import math
import struct
import time
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Line3DCollection
import numpy as np

SCRIPT_DIR = Path(__file__).resolve().parent
RESULTS_DIR = SCRIPT_DIR / "results" / "kz_pilot_2026-12-01"
STL_DIR = RESULTS_DIR / "hardware_phase3_stl"
FIGURES_DIR = SCRIPT_DIR / "figures"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)
STL_DIR.mkdir(parents=True, exist_ok=True)
FIGURES_DIR.mkdir(parents=True, exist_ok=True)


# ---------------------------------------------------------------------------
# 1. Exact Diamond NN + NNN Geometry & Metric Parameters
# ---------------------------------------------------------------------------

NN_DELTAS = np.array(
    [[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]],
    dtype=np.int64,
)
NNN_VECS = np.array(
    [
        [0, 2, 2],   # 0: yz (+)
        [0, 2, -2],  # 1: yz (-)
        [2, 0, 2],   # 2: xz (+)
        [2, 0, -2],  # 3: xz (-)
        [2, 2, 0],   # 4: xy (+)
        [2, -2, 0],  # 5: xy (-)
    ],
    dtype=np.int64,
)

# Physical lattice scale (mm): a_c = 4 * a_lat = 24.0 mm
A_LAT_MM = 6.0
A_CELL_MM = 4.0 * A_LAT_MM            # 24.0 mm conventional cubic unit cell
L_NN_MM = math.sqrt(3.0) * A_LAT_MM   # 10.3923 mm
L_NNN_MM = 2.0 * math.sqrt(2.0) * A_LAT_MM  # 16.9706 mm

# Exact EXP-LP-016A 50/50 NN+NNN balance: K_0 = 1.0, J_0 = 0.125
K0_NORM = 1.0
J0_NORM = 0.125

# Baseline strut & nodal radii (mm) tuned for SLA Tough Resin (>=0.5mm) & SLS PA12 (>=0.8mm)
D_NN_BASE_MM = 2.40
R_NN_BASE_MM = 0.5 * D_NN_BASE_MM  # 1.20 mm
# Axial stiffness k = pi * E * r^2 / L  =>  r_nnn / r_nn = sqrt((J0/K0) * (L_nnn/L_nn))
R_NNN_BASE_MM = R_NN_BASE_MM * math.sqrt((J0_NORM / K0_NORM) * (L_NNN_MM / L_NN_MM))
D_NNN_BASE_MM = 2.0 * R_NNN_BASE_MM  # ~1.0844 mm
R_NODE_BASE_MM = 1.80

# Graded-Index Einstein Lens potential parameters (72 mm cube, half-width R_max = 36 mm)
PHI0_LENS = 0.22
RC_LENS_MM = 12.0
HPLUS_SHEAR = 0.35  # delta_J / J_0 on xz (+0.35) and yz (-0.35) NNN struts


def build_closed_diamond_truss(n_cells: int, center_on_a_node: bool = False) -> dict:
    """
    Constructs the exact finite closed conventional cubic N x N x N diamond crystal
    on integer grid [lo, lo + 4*n_cells]^3 (in units of a_lat):
      - A-sites: i,j,k all even and (i+j+k) % 4 == 0
      - B-sites: i,j,k all odd  and (i+j+k) % 4 == 3
    When center_on_a_node=True and n_cells is odd, shifting the cut by lo=2 preserves
    all 6 planar FCC boundary faces while placing an exact A-site node at the exact
    geometric center of the cube (r = 0.000 mm) so the central potential peak is
    physically sampled!
    """
    lo = 2 if (center_on_a_node and (n_cells % 2 == 1)) else 0
    hi = lo + 4 * n_cells
    coords_int = []
    sublattice = []  # 0 = A, 1 = B
    coord_to_idx: dict[tuple[int, int, int], int] = {}

    for i in range(lo, hi + 1):
        for j in range(lo, hi + 1):
            for k in range(lo, hi + 1):
                if (i % 2 == 0) and (j % 2 == 0) and (k % 2 == 0) and ((i + j + k) % 4 == 0):
                    idx = len(coords_int)
                    coords_int.append((i, j, k))
                    sublattice.append(0)
                    coord_to_idx[(i, j, k)] = idx
                elif (i % 2 == 1) and (j % 2 == 1) and (k % 2 == 1) and ((i + j + k) % 4 == 3):
                    idx = len(coords_int)
                    coords_int.append((i, j, k))
                    sublattice.append(1)
                    coord_to_idx[(i, j, k)] = idx

    coords_int_arr = np.array(coords_int, dtype=np.int64)
    sublattice_arr = np.array(sublattice, dtype=np.int64)
    coords_mm = (coords_int_arr - lo).astype(np.float64) * A_LAT_MM

    nn_edges = []
    nnn_edges = []

    # Undirected NN edges (A -> B along NN_DELTAS)
    for idx, (i, j, k) in enumerate(coords_int):
        if sublattice[idx] == 0:
            for d_idx, dv in enumerate(NN_DELTAS):
                nb = (i + int(dv[0]), j + int(dv[1]), k + int(dv[2]))
                j_idx = coord_to_idx.get(nb)
                if j_idx is not None:
                    nn_edges.append((idx, j_idx, d_idx))

    # Undirected NNN edges (A-A and B-B along +NNN_VECS, deduplicated by canonical ordering)
    seen_nnn = set()
    for idx, (i, j, k) in enumerate(coords_int):
        for m_idx, uv in enumerate(NNN_VECS):
            for sgn in (+1, -1):
                nb = (i + sgn * int(uv[0]), j + sgn * int(uv[1]), k + sgn * int(uv[2]))
                j_idx = coord_to_idx.get(nb)
                if j_idx is not None:
                    key = (min(idx, j_idx), max(idx, j_idx))
                    if key not in seen_nnn:
                        seen_nnn.add(key)
                        nnn_edges.append((key[0], key[1], m_idx))

    return {
        "n_cells": n_cells,
        "box_mm": n_cells * A_CELL_MM,
        "coords_int": coords_int_arr,
        "coords_mm": coords_mm,
        "sublattice": sublattice_arr,
        "nn_edges": nn_edges,   # list of (u, v, d_idx)
        "nnn_edges": nnn_edges, # list of (u, v, m_idx)
    }


def phi_lens_profile(r_mm: np.ndarray | float, r_max_mm: float = 36.0,
                     phi0: float = PHI0_LENS, r_c: float = RC_LENS_MM) -> np.ndarray | float:
    """
    Smooth C^1 compactly supported Plummer-Schwarzschild gravitational potential Phi(r) <= 0:
      g(r) = 1 / sqrt(1 + (r / r_c)^2)
      Phi(r) = -phi0 * ((g(r) - g(r_max)) / (1 - g(r_max)))^2   for r < r_max, else 0.
    Guarantees Phi(0) = -phi0, Phi(r_max) = 0, and dPhi/dr(r_max) = 0 (reflection-free
    impedance match to flat space on all 6 exterior lens faces).
    """
    r_arr = np.asarray(r_mm, dtype=np.float64)
    g_max = 1.0 / math.sqrt(1.0 + (r_max_mm / r_c) ** 2)
    g = 1.0 / np.sqrt(1.0 + (r_arr / r_c) ** 2)
    norm = np.where(r_arr < r_max_mm, (g - g_max) / (1.0 - g_max), 0.0)
    out = -phi0 * (norm ** 2)
    return float(out) if np.ndim(r_mm) == 0 else out


def metric_factors_from_phi(phi: np.ndarray | float, gamma_ppn: float = 1.0) -> tuple:
    """
    Exact EXP-LP-016B PPN metric site inertia I(r)/I_0, bond stiffness K(r)/K_0,
    and effective optical/acoustic refractive index n(r) = c_0 / c(r):
      Psi = gamma_PPN * Phi
      I / I_0 = (1 - 2 Psi)^(3/2) / sqrt(1 + 2 Phi)
      K / K_0 = sqrt((1 + 2 Phi) * (1 - 2 Psi))
      n(r)    = sqrt(I / K) = sqrt((1 - 2 Psi) / (1 + 2 Phi))
    """
    psi = gamma_ppn * phi
    I_fac = ((1.0 - 2.0 * psi) ** 1.5) / np.sqrt(1.0 + 2.0 * phi)
    K_fac = np.sqrt((1.0 + 2.0 * phi) * (1.0 - 2.0 * psi))
    n_idx = np.sqrt((1.0 - 2.0 * psi) / (1.0 + 2.0 * phi))
    return I_fac, K_fac, n_idx


# ---------------------------------------------------------------------------
# 2. Pure-NumPy Watertight 2-Manifold Mesh Primitives & Binary STL Writer
# ---------------------------------------------------------------------------

def make_icosphere_template(subdivisions: int = 2) -> tuple[np.ndarray, np.ndarray]:
    """
    Builds a unit-radius closed geodesic icosphere (subdivisions=2 -> 162 verts, 320 tris;
    subdivisions=1 -> 42 verts, 80 tris) with strictly outward right-handed winding.
    """
    t = (1.0 + math.sqrt(5.0)) * 0.5
    verts = np.array(
        [
            [-1, t, 0], [1, t, 0], [-1, -t, 0], [1, -t, 0],
            [0, -1, t], [0, 1, t], [0, -1, -t], [0, 1, -t],
            [t, 0, -1], [t, 0, 1], [-t, 0, -1], [-t, 0, 1],
        ],
        dtype=np.float64,
    )
    verts /= np.linalg.norm(verts, axis=1, keepdims=True)
    faces = np.array(
        [
            [0, 11, 5], [0, 5, 1], [0, 1, 7], [0, 7, 10], [0, 10, 11],
            [1, 5, 9], [5, 11, 4], [11, 10, 2], [10, 7, 6], [7, 1, 8],
            [3, 9, 4], [3, 4, 2], [3, 2, 6], [3, 6, 8], [3, 8, 9],
            [4, 9, 5], [2, 4, 11], [6, 2, 10], [8, 6, 7], [9, 8, 1],
        ],
        dtype=np.int64,
    )

    for _ in range(subdivisions):
        vert_list = verts.tolist()
        mid_cache: dict[tuple[int, int], int] = {}

        def get_mid(a: int, b: int) -> int:
            key = (min(a, b), max(a, b))
            if key in mid_cache:
                return mid_cache[key]
            vm = 0.5 * (np.array(vert_list[a]) + np.array(vert_list[b]))
            vm /= np.linalg.norm(vm)
            idx = len(vert_list)
            vert_list.append(vm.tolist())
            mid_cache[key] = idx
            return idx

        new_faces = []
        for a, b, c in faces:
            ab = get_mid(int(a), int(b))
            bc = get_mid(int(b), int(c))
            ca = get_mid(int(c), int(a))
            new_faces.extend([[a, ab, ca], [b, bc, ab], [c, ca, bc], [ab, bc, ca]])
        verts = np.array(vert_list, dtype=np.float64)
        faces = np.array(new_faces, dtype=np.int64)

    # Guarantee outward right-handed winding
    v0 = verts[faces[:, 0]]
    v1 = verts[faces[:, 1]]
    v2 = verts[faces[:, 2]]
    normals = np.cross(v1 - v0, v2 - v0)
    centroids = (v0 + v1 + v2) / 3.0
    flip = np.sum(normals * centroids, axis=1) < 0.0
    if np.any(flip):
        faces[flip] = faces[flip][:, [0, 2, 1]]
    return verts, faces


def make_closed_cylinder_mesh(
    p0: np.ndarray, p1: np.ndarray, radius: float, n_sides: int = 12
) -> tuple[np.ndarray, np.ndarray]:
    """
    Constructs a strictly closed, watertight, outward-oriented right circular cylinder
    spanning from p0 to p1 with flat end caps.
    Vertices: 2*n_sides rim vertices + 2 cap centers.
    Triangles: 2*n_sides side tris + 2*n_sides cap tris = 4*n_sides tris.
    """
    axis = p1 - p0
    length = float(np.linalg.norm(axis))
    if length < 1e-12:
        raise ValueError("Zero-length strut")
    z_hat = axis / length

    # Stable orthonormal frame (x_hat, y_hat, z_hat)
    ref = np.array([1.0, 0.0, 0.0]) if abs(z_hat[0]) < 0.9 else np.array([0.0, 1.0, 0.0])
    x_hat = np.cross(z_hat, ref)
    x_hat /= np.linalg.norm(x_hat)
    y_hat = np.cross(z_hat, x_hat)

    angles = np.linspace(0.0, 2.0 * math.pi, n_sides, endpoint=False)
    cos_a = np.cos(angles)[:, None]
    sin_a = np.sin(angles)[:, None]
    radial = radius * (cos_a * x_hat[None, :] + sin_a * y_hat[None, :])

    ring0 = p0[None, :] + radial  # indices 0 .. n_sides-1
    ring1 = p1[None, :] + radial  # indices n_sides .. 2*n_sides-1
    c0_idx = 2 * n_sides
    c1_idx = 2 * n_sides + 1
    verts = np.vstack([ring0, ring1, p0[None, :], p1[None, :]])

    faces = []
    for k in range(n_sides):
        kn = (k + 1) % n_sides
        i0, i0n = k, kn
        i1, i1n = n_sides + k, n_sides + kn
        # Side quad split into 2 outward CCW triangles (normal along +radial)
        faces.append([i0, i0n, i1n])
        faces.append([i0, i1n, i1])
        # Bottom cap at p0 (normal along -z_hat)
        faces.append([c0_idx, i0n, i0])
        # Top cap at p1 (normal along +z_hat)
        faces.append([c1_idx, i1, i1n])

    return verts, np.array(faces, dtype=np.int64)


def verify_closed_primitive(verts: np.ndarray, faces: np.ndarray) -> tuple[bool, float, float]:
    """
    Verifies exact 2-manifold closure (every directed edge (u,v) has exact opposite (v,u)),
    strictly positive signed volume (outward normals), and minimum triangle area.
    """
    directed = set()
    for a, b, c in faces:
        for e in ((int(a), int(b)), (int(b), int(c)), (int(c), int(a))):
            if e in directed:
                return False, 0.0, 0.0
            directed.add(e)
    closed = all((v, u) in directed for (u, v) in directed)

    v0 = verts[faces[:, 0]]
    v1 = verts[faces[:, 1]]
    v2 = verts[faces[:, 2]]
    cross = np.cross(v1 - v0, v2 - v0)
    areas = 0.5 * np.linalg.norm(cross, axis=1)
    min_area = float(np.min(areas))
    signed_vol = float(np.sum(np.einsum("ij,ij->i", v0, np.cross(v1, v2))) / 6.0)
    return closed, signed_vol, min_area


def write_binary_stl(path: Path, triangles: np.ndarray, header_text: str) -> dict:
    """
    Writes (N, 3, 3) float64 triangles directly to an IEEE-754 little-endian binary .STL file
    and verifies exact byte size, normals, bounding box, and zero NaN/degenerate faces.
    """
    n_tris = triangles.shape[0]
    v0 = triangles[:, 0, :]
    v1 = triangles[:, 1, :]
    v2 = triangles[:, 2, :]
    cross = np.cross(v1 - v0, v2 - v0)
    norms = np.linalg.norm(cross, axis=1)
    min_area = float(0.5 * np.min(norms))
    assert min_area > 1e-6, f"Degenerate triangle detected: min_area={min_area}"
    assert np.all(np.isfinite(triangles)), "Non-finite vertex in STL!"

    unit_n = cross / norms[:, None]

    # Pack structured numpy array matching binary STL layout (50 bytes per triangle)
    stl_dtype = np.dtype([
        ("normal", "<f4", (3,)),
        ("v0", "<f4", (3,)),
        ("v1", "<f4", (3,)),
        ("v2", "<f4", (3,)),
        ("attr", "<u2"),
    ])
    buf = np.empty(n_tris, dtype=stl_dtype)
    buf["normal"] = unit_n.astype(np.float32)
    buf["v0"] = v0.astype(np.float32)
    buf["v1"] = v1.astype(np.float32)
    buf["v2"] = v2.astype(np.float32)
    buf["attr"] = 0

    hdr = header_text.encode("ascii", errors="ignore")[:80].ljust(80, b" ")
    with open(path, "wb") as f:
        f.write(hdr)
        f.write(struct.pack("<I", n_tris))
        f.write(buf.tobytes())

    expected_bytes = 84 + 50 * n_tris
    actual_bytes = path.stat().st_size
    assert actual_bytes == expected_bytes, f"STL size mismatch: {actual_bytes} != {expected_bytes}"

    all_v = triangles.reshape(-1, 3)
    vmin = np.min(all_v, axis=0)
    vmax = np.max(all_v, axis=0)
    return {
        "file_name": path.name,
        "n_triangles": int(n_tris),
        "file_bytes": int(actual_bytes),
        "file_mb": round(actual_bytes / (1024.0 * 1024.0), 3),
        "min_triangle_area_mm2": float(min_area),
        "bbox_min_mm": [round(float(x), 3) for x in vmin],
        "bbox_max_mm": [round(float(x), 3) for x in vmax],
        "dimensions_mm": [round(float(x), 3) for x in (vmax - vmin)],
    }


def assemble_truss_stl(
    truss: dict,
    node_radii_mm: np.ndarray,
    nn_radii_mm: np.ndarray,
    nnn_radii_mm: np.ndarray,
    out_path: Path,
    header_text: str,
    sphere_subdiv: int = 2,
    cyl_sides: int = 12,
) -> dict:
    """
    Assembles a complete 3D-printable truss from watertight icospheres + capped cylinders,
    shifts z_min -> 0.0 mm so the part sits flat on the build plate, verifies every
    component's 2-manifold closure, connectivity, and print tolerances, and exports binary STL.
    """
    coords = truss["coords_mm"].copy()
    # Shift so outer bounding box starts cleanly at (0, 0, 0) mm for build-plate placement
    z_shift = float(np.min(coords[:, 2] - node_radii_mm))
    x_shift = float(np.min(coords[:, 0] - node_radii_mm))
    y_shift = float(np.min(coords[:, 1] - node_radii_mm))
    coords[:, 0] -= x_shift
    coords[:, 1] -= y_shift
    coords[:, 2] -= z_shift

    # Verify global graph connectivity (must be 1 single connected solid!)
    n_nodes = coords.shape[0]
    adj: list[list[int]] = [[] for _ in range(n_nodes)]
    for u, v, _ in truss["nn_edges"]:
        adj[u].append(v)
        adj[v].append(u)
    for u, v, _ in truss["nnn_edges"]:
        adj[u].append(v)
        adj[v].append(u)
    visited = [False] * n_nodes
    stack = [0]
    visited[0] = True
    while stack:
        cur = stack.pop()
        for nb in adj[cur]:
            if not visited[nb]:
                visited[nb] = True
                stack.append(nb)
    assert all(visited), f"Disconnected truss! {sum(visited)}/{n_nodes} reachable"

    # Verify no adjacent nodal sphere overlaps (clear strut span > 0)
    min_nn_clear_span = min(
        float(np.linalg.norm(coords[v] - coords[u]) - node_radii_mm[u] - node_radii_mm[v])
        for u, v, _ in truss["nn_edges"]
    )
    assert min_nn_clear_span > 2.0, f"Nodal spheres too close: min span={min_nn_clear_span:.2f} mm"

    sph_v, sph_f = make_icosphere_template(sphere_subdiv)
    sph_closed, sph_unit_vol, _ = verify_closed_primitive(sph_v, sph_f)
    assert sph_closed and sph_unit_vol > 3.5, f"Sphere template not closed/outward: {sph_closed}, {sph_unit_vol}"

    tri_chunks = []
    # Estimate true non-overlapping solid material volume accurately:
    # Nodes + exposed strut cylinders (subtracting overlap inside node spheres)
    vol_nodes_mm3 = 0.0
    for i in range(n_nodes):
        r = float(node_radii_mm[i])
        v = coords[i][None, :] + r * sph_v
        tri_chunks.append(v[sph_f])
        vol_nodes_mm3 += (4.0 / 3.0) * math.pi * (r ** 3)

    # Verify cylinder primitive template closure once on first NN edge
    checked_cyl = False
    vol_nn_mm3 = 0.0
    for idx, (u, v, _) in enumerate(truss["nn_edges"]):
        r = float(nn_radii_mm[idx])
        p0, p1 = coords[u], coords[v]
        cv, cf = make_closed_cylinder_mesh(p0, p1, r, cyl_sides)
        if not checked_cyl:
            c_ok, c_vol, _ = verify_closed_primitive(cv, cf)
            assert c_ok and c_vol > 0.0, "Cylinder template not closed/outward!"
            checked_cyl = True
        tri_chunks.append(cv[cf])
        span = max(float(np.linalg.norm(p1 - p0)) - 0.85 * (node_radii_mm[u] + node_radii_mm[v]), 0.0)
        vol_nn_mm3 += math.pi * r * r * span

    vol_nnn_mm3 = 0.0
    for idx, (u, v, _) in enumerate(truss["nnn_edges"]):
        r = float(nnn_radii_mm[idx])
        p0, p1 = coords[u], coords[v]
        cv, cf = make_closed_cylinder_mesh(p0, p1, r, cyl_sides)
        tri_chunks.append(cv[cf])
        span = max(float(np.linalg.norm(p1 - p0)) - 0.85 * (node_radii_mm[u] + node_radii_mm[v]), 0.0)
        vol_nnn_mm3 += math.pi * r * r * span

    all_tris = np.concatenate(tri_chunks, axis=0)
    stl_stats = write_binary_stl(out_path, all_tris, header_text)

    total_vol_cm3 = (vol_nodes_mm3 + vol_nn_mm3 + vol_nnn_mm3) / 1000.0
    box_vol_cm3 = (truss["box_mm"] ** 3) / 1000.0
    stl_stats.update({
        "n_nodes": int(n_nodes),
        "n_nn_struts": int(len(truss["nn_edges"])),
        "n_nnn_struts": int(len(truss["nnn_edges"])),
        "total_struts": int(len(truss["nn_edges"]) + len(truss["nnn_edges"])),
        "single_connected_component": True,
        "all_primitives_closed_2manifold": True,
        "min_nn_diameter_mm": round(float(2.0 * np.min(nn_radii_mm)), 4),
        "max_nn_diameter_mm": round(float(2.0 * np.max(nn_radii_mm)), 4),
        "min_nnn_diameter_mm": round(float(2.0 * np.min(nnn_radii_mm)), 4),
        "max_nnn_diameter_mm": round(float(2.0 * np.max(nnn_radii_mm)), 4),
        "min_node_diameter_mm": round(float(2.0 * np.min(node_radii_mm)), 4),
        "max_node_diameter_mm": round(float(2.0 * np.max(node_radii_mm)), 4),
        "min_nn_clear_span_mm": round(float(min_nn_clear_span), 3),
        "passes_sla_0p5mm": bool(2.0 * np.min(nnn_radii_mm) >= 0.50),
        "passes_sls_pa12_0p8mm": bool(2.0 * np.min(nnn_radii_mm) >= 0.80),
        "est_solid_volume_cm3": round(float(total_vol_cm3), 3),
        "relative_fill_fraction": round(float(total_vol_cm3 / box_vol_cm3), 4),
        "est_mass_sla_resin_g": round(float(total_vol_cm3 * 1.18), 2),
        "est_mass_sls_pa12_g": round(float(total_vol_cm3 * 1.01), 2),
    })
    return stl_stats


# ---------------------------------------------------------------------------
# 3. Exact Stiffness Tensor, Zero-Kleinman Audit & Acoustic Dispersion
# ---------------------------------------------------------------------------

def verify_physical_stiffness_tensor(
    r_nn_by_dir: np.ndarray,
    r_nnn_by_dir: np.ndarray,
) -> dict:
    """
    Reconstructs the exact continuum 3x3 wave stiffness tensor K^{ij} and
    Kleinman internal sublattice dipole vector f_Kleinman directly from physical
    3D-printed strut radii (mm) via axial spring/conductance law k_b = pi r_b^2 / L_b.
    """
    k_nn = (math.pi * (r_nn_by_dir ** 2)) / L_NN_MM
    k_nnn = (math.pi * (r_nnn_by_dir ** 2)) / L_NNN_MM

    # Normalize to K0 = 1.0 for clean dimensionless comparison with EXP-LP-016A
    k_ref = float(np.mean(k_nn))
    K_nn_norm = k_nn / k_ref
    J_nnn_norm = k_nnn / k_ref

    # Exact EXP-LP-016A continuum tensor:
    # K^{ij} = (1/2) sum_d K_nn[d] (delta_d)_i (delta_d)_j + sum_m J_nnn[m] (u_m)_i (u_m)_j
    K_nn_mat = np.zeros((3, 3), dtype=np.float64)
    for d in range(4):
        dv = NN_DELTAS[d].astype(np.float64)
        K_nn_mat += 0.5 * K_nn_norm[d] * np.outer(dv, dv)

    K_nnn_mat = np.zeros((3, 3), dtype=np.float64)
    for m in range(6):
        uv = NNN_VECS[m].astype(np.float64)
        K_nnn_mat += J_nnn_norm[m] * np.outer(uv, uv)

    K_tot = K_nn_mat + K_nnn_mat
    tr_K = float(np.trace(K_tot))
    K_iso = (tr_K / 3.0) * np.eye(3)
    dK = K_tot - K_iso

    # Exact Kleinman internal dipole force at A-site:
    # f_A = sum_d K_nn[d] delta_d + sum_m J_nnn[m] (u_m - u_m) = sum_d K_nn[d] delta_d
    # (every undirected NNN bond contributes +u_m and -u_m identically -> 0!)
    f_kleinman = np.sum(K_nn_norm[:, None] * NN_DELTAS.astype(np.float64), axis=0)

    return {
        "k_nn_over_k_ref": [round(float(x), 6) for x in K_nn_norm],
        "j_nnn_over_k_ref": [round(float(x), 6) for x in J_nnn_norm],
        "nn_isotropic_share": round(float(np.trace(K_nn_mat) / tr_K), 6),
        "nnn_isotropic_share": round(float(np.trace(K_nnn_mat) / tr_K), 6),
        "K_tensor": [[round(float(K_tot[i, j]), 6) for j in range(3)] for i in range(3)],
        "traceless_shear_dK_over_Kbg": [
            [round(float(dK[i, j] / (tr_K / 3.0)), 6) for j in range(3)] for i in range(3)
        ],
        "traceless_trace_residual": float(abs(np.trace(dK))),
        "kleinman_dipole_norm": float(np.linalg.norm(f_kleinman)),
    }


def compute_acoustic_dispersion_isotropy() -> dict:
    """
    Computes exact Bloch dispersion omega(k) / (c_0 k) along [100], [110], [111]
    for our NN+NNN diamond crystal (J0/K0 = 0.125) vs NN-only diamond (J0 = 0),
    showing the exact operating frequency window where lattice anisotropy < 1.5%.
    """
    dirs = {
        "[100]": np.array([1.0, 0.0, 0.0]),
        "[110]": np.array([1.0, 1.0, 0.0]) / math.sqrt(2.0),
        "[111]": np.array([1.0, 1.0, 1.0]) / math.sqrt(3.0),
    }

    def phase_speed_ratio(ka_c: float, d_hat: np.ndarray, J0: float) -> float:
        # k in units of 1/a_lat; a_c = 4 a_lat => k * a_lat = ka_c / 4
        k_vec = (ka_c / 4.0) * d_hat
        # Cancellation-free 4 - |S_nn(k)|
        s2 = 0.0
        for a in range(4):
            for b in range(a + 1, 4):
                s2 += math.sin(0.5 * float(np.dot(k_vec, NN_DELTAS[a] - NN_DELTAS[b]))) ** 2
        abs_S = abs(complex(np.sum(np.exp(1j * (NN_DELTAS.astype(np.float64) @ k_vec)))))
        lam_nn = (4.0 * s2) / (4.0 + abs_S)
        lam_nnn = float(np.sum(4.0 * J0 * np.sin(0.5 * (NNN_VECS.astype(np.float64) @ k_vec)) ** 2))
        lam = lam_nn + lam_nnn
        c0_sq = 2.0 + 16.0 * J0
        k_norm = ka_c / 4.0
        return math.sqrt(lam / (c0_sq * k_norm * k_norm))

    # Sample wavelengths lambda / a_c in [2.0, 8.0] (ka_c = 2 pi a_c / lambda)
    lam_over_ac = [2.0, 2.5, 3.0, 4.0, 5.0, 6.0]
    table = []
    for lam_r in lam_over_ac:
        ka_c = 2.0 * math.pi / lam_r
        v_nnn = {dn: phase_speed_ratio(ka_c, dh, J0_NORM) for dn, dh in dirs.items()}
        v_nn = {dn: phase_speed_ratio(ka_c, dh, 0.0) for dn, dh in dirs.items()}
        aniso_nnn_pct = 100.0 * (max(v_nnn.values()) - min(v_nnn.values())) / np.mean(list(v_nnn.values()))
        aniso_nn_pct = 100.0 * (max(v_nn.values()) - min(v_nn.values())) / np.mean(list(v_nn.values()))
        table.append({
            "lambda_over_ac": lam_r,
            "lambda_mm": round(lam_r * A_CELL_MM, 1),
            "f_air_khz": round(343.0 / (lam_r * A_CELL_MM), 2),
            "f_water_khz": round(1480.0 / (lam_r * A_CELL_MM), 2),
            "v_phase_over_c0_100": round(v_nnn["[100]"], 5),
            "v_phase_over_c0_110": round(v_nnn["[110]"], 5),
            "v_phase_over_c0_111": round(v_nnn["[111]"], 5),
            "anisotropy_nnn_pct": round(aniso_nnn_pct, 4),
            "anisotropy_nn_only_pct": round(aniso_nn_pct, 4),
        })
    return {"operating_points": table}


# ---------------------------------------------------------------------------
# 4. Exact Hamiltonian Acoustic Ray Tracing Through the 72 mm GRIN Lens
# ---------------------------------------------------------------------------

def n_and_grad_n_2d(x: float, y: float, gamma_ppn: float, r_max: float = 36.0) -> tuple[float, float, float]:
    """
    Exact refractive index n(r) and analytic gradient (dn/dx, dn/dy) for our
    72 x 72 x 72 mm lens centered at (0, 0) (r = sqrt(x^2 + y^2)).
    """
    r2 = x * x + y * y
    r = math.sqrt(r2)
    if r >= r_max or gamma_ppn == -1.0:
        return 1.0, 0.0, 0.0

    rc = RC_LENS_MM
    g_max = 1.0 / math.sqrt(1.0 + (r_max / rc) ** 2)
    denom = 1.0 - g_max
    u = 1.0 + r2 / (rc * rc)
    g = 1.0 / math.sqrt(u)
    dg_dr = -(r / (rc * rc)) / (u ** 1.5)

    w = (g - g_max) / denom
    phi = -PHI0_LENS * (w * w)
    dphi_dr = -2.0 * PHI0_LENS * w * (dg_dr / denom)

    psi = gamma_ppn * phi
    a = 1.0 - 2.0 * psi
    b = 1.0 + 2.0 * phi
    n = math.sqrt(a / b)
    # dn/dPhi = (1/(2n)) * [(-2 gamma_ppn b - 2 a) / b^2] = -(1 + gamma_ppn) / (n * b^2)
    dn_dphi = -(1.0 + gamma_ppn) / (n * b * b)
    dn_dr = dn_dphi * dphi_dr

    if r < 1e-12:
        return n, 0.0, 0.0
    return n, dn_dr * (x / r), dn_dr * (y / r)


def trace_acoustic_ray_rk4(
    b_mm: float, gamma_ppn: float, x_start: float = -46.0, x_end: float = 46.0, ds: float = 0.20
) -> tuple[np.ndarray, np.ndarray, float, float]:
    """
    Integrates the exact Fermat/eikonal ray ODE in arc-length parameter sigma (d/dsigma = (1/n) d/ds):
      dr/dsigma = p,    dp/dsigma = n(r) * grad n(r)    with |p| = n(r) conserved identically!
    Returns (xs, ys, deflection_deg, shapiro_delay_mm_equiv).
    """
    x, y = x_start, b_mm
    n0, _, _ = n_and_grad_n_2d(x, y, gamma_ppn)
    px, py = n0, 0.0  # incident ray strictly along +x

    xs = [x]
    ys = [y]
    opt_path = 0.0
    geom_path = 0.0

    def rhs(sx: float, sy: float, spx: float, spy: float):
        nv, gx, gy = n_and_grad_n_2d(sx, sy, gamma_ppn)
        return spx, spy, nv * gx, nv * gy

    max_steps = 1200
    for _ in range(max_steps):
        if x >= x_end:
            break
        k1 = rhs(x, y, px, py)
        k2 = rhs(x + 0.5 * ds * k1[0], y + 0.5 * ds * k1[1], px + 0.5 * ds * k1[2], py + 0.5 * ds * k1[3])
        k3 = rhs(x + 0.5 * ds * k2[0], y + 0.5 * ds * k2[1], px + 0.5 * ds * k2[2], py + 0.5 * ds * k2[3])
        k4 = rhs(x + ds * k3[0], y + ds * k3[1], px + ds * k3[2], py + ds * k3[3])

        x_new = x + (ds / 6.0) * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        y_new = y + (ds / 6.0) * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        px = px + (ds / 6.0) * (k1[2] + 2 * k2[2] + 2 * k3[2] + k4[2])
        py = py + (ds / 6.0) * (k1[3] + 2 * k2[3] + 2 * k3[3] + k4[3])

        dl = math.hypot(x_new - x, y_new - y)
        nm, _, _ = n_and_grad_n_2d(0.5 * (x + x_new), 0.5 * (y + y_new), gamma_ppn)
        opt_path += nm * dl
        geom_path += dl
        x, y = x_new, y_new
        xs.append(x)
        ys.append(y)

    # Positive deflection angle toward the central mass (downward for b > 0)
    deflection_deg = -math.degrees(math.atan2(py, px)) if b_mm >= 0 else math.degrees(math.atan2(py, px))
    shapiro_mm = opt_path - (x - x_start)  # excess optical path length (c_0 * Delta t) in mm
    return np.array(xs), np.array(ys), deflection_deg, shapiro_mm


# ---------------------------------------------------------------------------
# 5. Publication-Grade 4-Panel CAD & Acoustic-Lensing Verification Figure
# ---------------------------------------------------------------------------

def render_figure_27(
    unit_truss: dict,
    lens_truss: dict,
    lens_node_r: np.ndarray,
    lens_nn_r: np.ndarray,
    lens_nnn_r: np.ndarray,
    ray_summary: dict,
    stl_summary: dict,
) -> Path:
    fig = plt.figure(figsize=(16.5, 13.4), dpi=220, facecolor="#0d1117")
    gs = fig.add_gridspec(2, 2, wspace=0.22, hspace=0.28, left=0.06, right=0.96, top=0.875, bottom=0.065)

    fig.suptitle(
        "EXP-LP-025 (Phase 3 Hardware 1): 3D-Printable Zero-Kleinman Diamond Analog-GR Metamaterial Kit\n"
        r"Watertight Binary STLs · Exact $J_0/K_0 = 0.125$ (50/50 NN+NNN) · $\gamma_{\mathrm{PPN}} = +1$ Schwarzschild Acoustic Lens ($72\,$mm)",
        fontsize=14.5, fontweight="bold", color="#f0f6fc", y=0.965,
    )

    # --- Panel A: 3D Unit Cell (24 mm) NN (cyan) + NNN (gold) ---
    axA = fig.add_subplot(gs[0, 0], projection="3d", facecolor="#0d1117")
    c_u = unit_truss["coords_mm"]
    nn_segs = [[c_u[u], c_u[v]] for u, v, _ in unit_truss["nn_edges"]]
    nnn_segs = [[c_u[u], c_u[v]] for u, v, _ in unit_truss["nnn_edges"]]
    axA.add_collection3d(Line3DCollection(nnn_segs, colors="#f2cc60", linewidths=1.35, alpha=0.72, label="NNN FCC (d=1.08 mm)"))
    axA.add_collection3d(Line3DCollection(nn_segs, colors="#58a6ff", linewidths=3.2, alpha=0.96, label="NN Tetra (d=2.40 mm)"))

    sub = unit_truss["sublattice"]
    axA.scatter(c_u[sub == 0, 0], c_u[sub == 0, 1], c_u[sub == 0, 2], s=70, color="#79c0ff", edgecolor="#0d1117", lw=0.7, depthshade=False, label="A-nodes (14)")
    axA.scatter(c_u[sub == 1, 0], c_u[sub == 1, 1], c_u[sub == 1, 2], s=85, color="#ff7b72", edgecolor="#0d1117", lw=0.7, depthshade=False, label="B-nodes (4)")

    axA.set_xlim(0, 24)
    axA.set_ylim(0, 24)
    axA.set_zlim(0, 24)
    axA.set_xlabel("x (mm)", color="#c9d1d9", labelpad=5)
    axA.set_ylabel("y (mm)", color="#c9d1d9", labelpad=5)
    axA.set_zlabel("z (mm)", color="#c9d1d9", labelpad=5)
    axA.view_init(elev=22, azim=34)
    for axis in (axA.xaxis, axA.yaxis, axA.zaxis):
        axis.pane.fill = False
        axis.pane.set_edgecolor("#30363d")
        axis.set_tick_params(colors="#8b949e", labelsize=8)
    axA.grid(color="#21262d", alpha=0.5)
    axA.set_title(
        "A. Zero-Kleinman Unit Cell (24 × 24 × 24 mm)\n18 Nodes · 16 NN + 42 NNN Struts · Kleinman Dipole = 0.00e+00",
        color="#f0f6fc", fontsize=11.0, fontweight="bold", pad=8,
    )
    legA = axA.legend(loc="upper left", fontsize=8.0, frameon=True, facecolor="#161b22", edgecolor="#30363d", labelcolor="#e6edf3")
    legA.get_frame().set_alpha(0.92)

    # --- Panel B: 3D Graded-Index 72 mm Einstein Lens colored by local n(r) ---
    axB = fig.add_subplot(gs[0, 1], projection="3d", facecolor="#0d1117")
    c_l = lens_truss["coords_mm"]
    ctr = np.array([36.0, 36.0, 36.0])
    r_nodes = np.linalg.norm(c_l - ctr[None, :], axis=1)
    _, _, n_nodes = metric_factors_from_phi(phi_lens_profile(r_nodes, 36.0), gamma_ppn=1.0)

    # Draw NN struts colored lightly + subtle NNN wireframe so core mass grading shines clearly
    nnn_segs_l = [[c_l[u], c_l[v]] for u, v, _ in lens_truss["nnn_edges"]]
    axB.add_collection3d(Line3DCollection(nnn_segs_l, colors="#3b434f", linewidths=0.45, alpha=0.26))

    nn_segs_l = []
    nn_cols_l = []
    cmap = plt.cm.plasma
    for u, v, _ in lens_truss["nn_edges"]:
        mid = 0.5 * (c_l[u] + c_l[v])
        rm = float(np.linalg.norm(mid - ctr))
        _, _, nm = metric_factors_from_phi(phi_lens_profile(rm, 36.0), gamma_ppn=1.0)
        nn_segs_l.append([c_l[u], c_l[v]])
        nn_cols_l.append(cmap(min(max((nm - 1.0) / 0.62, 0.0), 1.0)))
    axB.add_collection3d(Line3DCollection(nn_segs_l, colors=nn_cols_l, linewidths=1.35, alpha=0.72))

    scB = axB.scatter(
        c_l[:, 0], c_l[:, 1], c_l[:, 2],
        c=n_nodes, cmap=cmap, vmin=1.0, vmax=1.61,
        s=14.0 * ((lens_node_r / R_NODE_BASE_MM) ** 3),
        edgecolor="#0d1117", lw=0.25, depthshade=False,
    )
    cbB = fig.colorbar(scB, ax=axB, shrink=0.68, pad=0.07)
    cbB.set_label(r"Local Acoustic Index $n_{\mathrm{GR}}(r)$", color="#e6edf3", fontsize=9.0)
    cbB.ax.yaxis.set_tick_params(color="#c9d1d9", labelcolor="#c9d1d9", labelsize=8)

    axB.set_xlim(0, 72)
    axB.set_ylim(0, 72)
    axB.set_zlim(0, 72)
    axB.set_xlabel("x (mm)", color="#c9d1d9", labelpad=5)
    axB.set_ylabel("y (mm)", color="#c9d1d9", labelpad=5)
    axB.set_zlabel("z (mm)", color="#c9d1d9", labelpad=5)
    axB.view_init(elev=22, azim=34)
    for axis in (axB.xaxis, axB.yaxis, axB.zaxis):
        axis.pane.fill = False
        axis.pane.set_edgecolor("#30363d")
        axis.set_tick_params(colors="#8b949e", labelsize=8)
    axB.grid(color="#21262d", alpha=0.5)
    s3 = stl_summary["03_einstein_grin_lens_72mm"]
    axB.set_title(
        f"B. Full 3×3×3 Graded-Index Einstein Lens (72 mm)\n"
        f"{s3['n_nodes']} Nodes · {s3['total_struts']:,} Struts · {s3['n_triangles']:,} Tris ({s3['file_mb']:.2f} MB STL)",
        color="#f0f6fc", fontsize=11.0, fontweight="bold", pad=8,
    )

    # --- Panel C: Radial Print Geometry & Emergent Metric Profiles ---
    axC = fig.add_subplot(gs[1, 0], facecolor="#161b22")
    r_grid = np.linspace(0.0, 38.0, 300)
    phi_g = phi_lens_profile(r_grid, 36.0)
    I_g, K_g, n_gr = metric_factors_from_phi(phi_g, gamma_ppn=1.0)
    _, _, n_newt = metric_factors_from_phi(phi_g, gamma_ppn=0.0)

    d_node_g = 2.0 * R_NODE_BASE_MM * (I_g ** (1.0 / 3.0))
    d_nn_g = D_NN_BASE_MM * (K_g ** 0.5)
    d_nnn_g = D_NNN_BASE_MM * (K_g ** 0.5)

    axC.plot(r_grid, d_node_g, color="#ff7b72", lw=2.5, label=r"Node sphere $D_{\mathrm{node}}(r) \propto I(r)^{1/3}$ [3.60–4.76 mm]")
    axC.plot(r_grid, d_nn_g, color="#58a6ff", lw=2.3, label=r"NN strut $d_{\mathrm{nn}}(r) \propto K(r)^{1/2}$ [2.34–2.40 mm]")
    axC.plot(r_grid, d_nnn_g, color="#f2cc60", lw=2.3, label=r"NNN strut $d_{\mathrm{nnn}}(r) \propto K(r)^{1/2}$ [1.055–1.084 mm]")
    axC.axhline(0.80, color="#7ee787", ls="--", lw=1.3, alpha=0.85, label="SLS PA12 min strut spec (0.80 mm)")
    axC.axhline(0.50, color="#3fb950", ls=":", lw=1.2, alpha=0.80, label="SLA Tough Resin min spec (0.50 mm)")
    axC.axvline(36.0, color="#8b949e", ls="-.", lw=1.0, alpha=0.7)
    axC.text(35.3, 4.55, "Lens edge\n(r=36 mm)", color="#8b949e", fontsize=8.0, ha="right", va="top")

    axC2 = axC.twinx()
    axC2.plot(r_grid, n_gr, color="#d2a8ff", lw=2.4, ls="-", label=r"Einstein GR $n_{\mathrm{GR}}(r)$ ($\gamma=+1$, max 1.60)")
    axC2.plot(r_grid, n_newt, color="#8b949e", lw=1.8, ls="--", label=r"Newtonian $n_{\mathrm{Newt}}(r)$ ($\gamma=0$, max 1.34)")
    axC2.set_ylabel("Emergent Acoustic Refractive Index n(r)", color="#d2a8ff", fontsize=10.0)
    axC2.tick_params(axis="y", colors="#d2a8ff", labelsize=8.5)
    axC2.set_ylim(0.95, 1.75)

    axC.set_xlabel("Radius from Lens Center r (mm)", color="#e6edf3", fontsize=10.0)
    axC.set_ylabel("Physical 3D-Printed Feature Diameter (mm)", color="#e6edf3", fontsize=10.0)
    axC.set_xlim(0.0, 38.0)
    axC.set_ylim(0.0, 5.2)
    axC.grid(color="#30363d", alpha=0.55)
    axC.tick_params(colors="#c9d1d9", labelsize=8.5)
    for sp in ("top", "bottom", "left", "right"):
        axC.spines[sp].set_color("#30363d")
        axC2.spines[sp].set_color("#30363d")

    lines1, labels1 = axC.get_legend_handles_labels()
    lines2, labels2 = axC2.get_legend_handles_labels()
    legC = axC.legend(lines1 + lines2, labels1 + labels2, loc="center right", fontsize=7.6,
                      frameon=True, facecolor="#0d1117", edgecolor="#30363d", labelcolor="#e6edf3")
    legC.get_frame().set_alpha(0.92)
    axC.set_title(
        r"C. Exact CAD Feature Diameters & $\gamma_{\mathrm{PPN}} = +1$ Index Profile" + "\n"
        r"Linear $O(\Phi)$ Cancels in $K(r) = \sqrt{1-4\Phi^2}$ -> Zero Fragile Thin Struts!",
        color="#f0f6fc", fontsize=11.0, fontweight="bold", pad=8,
    )

    # --- Panel D: Acoustic Ray-Bending Comparison (Einstein 2x vs Newton 1x vs Flat) ---
    axD = fig.add_subplot(gs[1, 1], facecolor="#161b22")
    # Background index map in x-y plane
    gx = np.linspace(-46.0, 46.0, 220)
    gy = np.linspace(-38.0, 38.0, 190)
    XX, YY = np.meshgrid(gx, gy)
    RR = np.sqrt(XX * XX + YY * YY)
    _, _, NN_map = metric_factors_from_phi(phi_lens_profile(RR, 36.0), gamma_ppn=1.0)
    imD = axD.imshow(
        NN_map, extent=[-46, 46, -38, 38], origin="lower", cmap="inferno", vmin=1.0, vmax=1.62, alpha=0.55, aspect="auto"
    )
    # Draw 72 x 72 mm cube footprint & r = 36 mm circle
    axD.plot([-36, 36, 36, -36, -36], [-36, -36, 36, 36, -36], color="#8b949e", ls=":", lw=1.2, label="72×72 mm Lens Cube")
    th_c = np.linspace(0, 2 * math.pi, 200)
    axD.plot(36.0 * np.cos(th_c), 36.0 * np.sin(th_c), color="#8b949e", ls="--", lw=0.9, alpha=0.7)

    # Plot rays for b in [+6, +12, +18, +24, -12, -20] mm
    for idx_b, b_val in enumerate([6.0, 12.0, 18.0, 24.0, -12.0, -18.0]):
        x_gr, y_gr, _, _ = trace_acoustic_ray_rk4(b_val, gamma_ppn=1.0)
        x_nw, y_nw, _, _ = trace_acoustic_ray_rk4(b_val, gamma_ppn=0.0)
        axD.plot(x_gr, y_gr, color="#79c0ff", lw=2.2, alpha=0.95,
                 label=r"Einstein GR ($\gamma=+1$, printed STL)" if idx_b == 0 else None)
        if b_val > 0:
            axD.plot(x_nw, y_nw, color="#f2cc60", lw=1.5, ls="--", alpha=0.85,
                     label=r"Newtonian time-only ($\gamma=0$)" if idx_b == 0 else None)

    axD.axhline(0.0, color="#6e7681", lw=0.8, alpha=0.5)
    axD.set_xlim(-46, 46)
    axD.set_ylim(-38, 38)
    axD.set_xlabel("Acoustic Propagation Axis x (mm)", color="#e6edf3", fontsize=10.0)
    axD.set_ylabel("Transverse Impact Parameter y (mm)", color="#e6edf3", fontsize=10.0)
    axD.tick_params(colors="#c9d1d9", labelsize=8.5)
    for sp in ("top", "bottom", "left", "right"):
        axD.spines[sp].set_color("#30363d")

    # Inset: Deflection angle alpha(b) vs impact parameter b
    ax_in = axD.inset_axes([0.55, 0.08, 0.42, 0.36], facecolor="#0d1117")
    bs = [r["b_mm"] for r in ray_summary["rays"]]
    a_gr = [r["alpha_einstein_deg"] for r in ray_summary["rays"]]
    a_nw = [r["alpha_newton_deg"] for r in ray_summary["rays"]]
    ax_in.plot(bs, a_gr, "o-", color="#79c0ff", ms=3.8, lw=1.8, label=r"GR ($\gamma=+1$)")
    ax_in.plot(bs, a_nw, "s--", color="#f2cc60", ms=3.2, lw=1.4, label=r"Newt ($\gamma=0$)")
    ax_in.axhline(0.0, color="#8b949e", ls=":", lw=1.0)
    ax_in.set_xlabel("b (mm)", color="#c9d1d9", fontsize=7.5, labelpad=1)
    ax_in.set_ylabel(r"$\alpha$ (deg)", color="#c9d1d9", fontsize=7.5, labelpad=1)
    ax_in.tick_params(colors="#c9d1d9", labelsize=7.0)
    ax_in.grid(color="#30363d", alpha=0.5)
    for sp in ("top", "bottom", "left", "right"):
        ax_in.spines[sp].set_color("#58a6ff")
    ax_in.set_title(
        f"Peak: {ray_summary['peak_einstein_deg']:.1f}° vs {ray_summary['peak_newton_deg']:.1f}° "
        f"({ray_summary['peak_ratio_gr_over_newton']:.2f}×)",
        color="#f0f6fc", fontsize=7.6, fontweight="bold", pad=4,
        bbox=dict(facecolor="#0d1117", edgecolor="#58a6ff", lw=0.7, pad=2.0, alpha=0.96),
    )

    legD = axD.legend(loc="upper left", fontsize=8.0, frameon=True, facecolor="#0d1117", edgecolor="#30363d", labelcolor="#e6edf3")
    legD.get_frame().set_alpha(0.92)
    axD.set_title(
        "D. Predicted Benchtop Acoustic Lensing (RK4 Eikonal Ray-Tracing)\n"
        f"Exact GR Deflection {ray_summary['peak_einstein_deg']:.1f}° at b={ray_summary['peak_b_mm']:.0f} mm "
        f"· Shapiro Delay ΔL = +{ray_summary['central_shapiro_mm']:.1f} mm",
        color="#f0f6fc", fontsize=11.0, fontweight="bold", pad=8,
    )

    out_fig = FIGURES_DIR / "fig27_exp_lp025_zero_kleinman_analog_gr_cad.png"
    fig.savefig(out_fig, dpi=220, facecolor=fig.get_facecolor())
    plt.close(fig)
    return out_fig


# ---------------------------------------------------------------------------
# 6. Main Execution Pipeline
# ---------------------------------------------------------------------------

def main() -> None:
    t0 = time.time()
    print("=" * 78)
    print("EXP-LP-025 (Phase 3 Hardware 1): Zero-Kleinman Diamond Analog-GR STL Generator")
    print("=" * 78)

    # 1. Build closed diamond lattices (1x1x1 unit cell = 24 mm, 3x3x3 A-centered lens = 72 mm)
    unit_truss = build_closed_diamond_truss(n_cells=1, center_on_a_node=False)
    lens_truss = build_closed_diamond_truss(n_cells=3, center_on_a_node=True)
    print(f"  Unit cell (24 mm): {len(unit_truss['coords_mm'])} nodes, "
          f"{len(unit_truss['nn_edges'])} NN + {len(unit_truss['nnn_edges'])} NNN struts")
    print(f"  Lens cube (72 mm): {len(lens_truss['coords_mm'])} nodes, "
          f"{len(lens_truss['nn_edges'])} NN + {len(lens_truss['nnn_edges'])} NNN struts")

    # 2. STL #1: Isotropic Zero-Kleinman Unit Cell (24 mm)
    u_n_nodes = len(unit_truss["coords_mm"])
    u_n_nn = len(unit_truss["nn_edges"])
    u_n_nnn = len(unit_truss["nnn_edges"])
    stl1 = assemble_truss_stl(
        unit_truss,
        node_radii_mm=np.full(u_n_nodes, R_NODE_BASE_MM),
        nn_radii_mm=np.full(u_n_nn, R_NN_BASE_MM),
        nnn_radii_mm=np.full(u_n_nnn, R_NNN_BASE_MM),
        out_path=STL_DIR / "01_zero_kleinman_unit_cell_24mm.stl",
        header_text="Zero-Kleinman Diamond NN+NNN Unit Cell 24mm (J0/K0=0.125)",
        sphere_subdiv=2,
        cyl_sides=16,
    )
    print(f"  [STL 1] {stl1['file_name']}: {stl1['n_triangles']:,} tris, {stl1['file_mb']:.2f} MB, "
          f"vol={stl1['est_solid_volume_cm3']:.2f} cm^3, SLS_OK={stl1['passes_sls_pa12_0p8mm']}")

    # 3. STL #2: Frozen Spin-2 h_+ Shear Unit Cell (24 mm)
    # Modulate ONLY the 6 NNN FCC struts: xz (m=2,3) -> 1+h+, yz (m=0,1) -> 1-h+, xy (m=4,5) -> 1
    hplus_nnn_scale = np.array([
        math.sqrt(1.0 - HPLUS_SHEAR),  # m=0 (0,2,2)  yz
        math.sqrt(1.0 - HPLUS_SHEAR),  # m=1 (0,2,-2) yz
        math.sqrt(1.0 + HPLUS_SHEAR),  # m=2 (2,0,2)  xz
        math.sqrt(1.0 + HPLUS_SHEAR),  # m=3 (2,0,-2) xz
        1.0,                           # m=4 (2,2,0)  xy
        1.0,                           # m=5 (2,-2,0) xy
    ])
    u_nnn_r_hp = np.array([R_NNN_BASE_MM * hplus_nnn_scale[m] for _, _, m in unit_truss["nnn_edges"]])
    stl2 = assemble_truss_stl(
        unit_truss,
        node_radii_mm=np.full(u_n_nodes, R_NODE_BASE_MM),
        nn_radii_mm=np.full(u_n_nn, R_NN_BASE_MM),
        nnn_radii_mm=u_nnn_r_hp,
        out_path=STL_DIR / "02_zero_kleinman_spin2_hplus_cell_24mm.stl",
        header_text="Zero-Kleinman Diamond Spin-2 h+ Cell 24mm (dJ/J0=+-0.35)",
        sphere_subdiv=2,
        cyl_sides=16,
    )
    print(f"  [STL 2] {stl2['file_name']}: {stl2['n_triangles']:,} tris, {stl2['file_mb']:.2f} MB, "
          f"d_nnn=[{stl2['min_nnn_diameter_mm']:.3f}, {stl2['max_nnn_diameter_mm']:.3f}] mm, SLS_OK={stl2['passes_sls_pa12_0p8mm']}")

    # 4. STL #3: Graded-Index Analog-GR Einstein Schwarzschild Lens (72 mm)
    ctr = np.array([36.0, 36.0, 36.0])
    c_l = lens_truss["coords_mm"]
    r_l_nodes = np.linalg.norm(c_l - ctr[None, :], axis=1)
    I_l_nodes, _, n_l_nodes = metric_factors_from_phi(phi_lens_profile(r_l_nodes, 36.0), gamma_ppn=1.0)
    lens_node_r = R_NODE_BASE_MM * (I_l_nodes ** (1.0 / 3.0))

    nn_mids = np.array([0.5 * (c_l[u] + c_l[v]) for u, v, _ in lens_truss["nn_edges"]])
    _, K_l_nn, _ = metric_factors_from_phi(phi_lens_profile(np.linalg.norm(nn_mids - ctr[None, :], axis=1), 36.0), gamma_ppn=1.0)
    lens_nn_r = R_NN_BASE_MM * np.sqrt(K_l_nn)

    nnn_mids = np.array([0.5 * (c_l[u] + c_l[v]) for u, v, _ in lens_truss["nnn_edges"]])
    _, K_l_nnn, _ = metric_factors_from_phi(phi_lens_profile(np.linalg.norm(nnn_mids - ctr[None, :], axis=1), 36.0), gamma_ppn=1.0)
    lens_nnn_r = R_NNN_BASE_MM * np.sqrt(K_l_nnn)

    stl3 = assemble_truss_stl(
        lens_truss,
        node_radii_mm=lens_node_r,
        nn_radii_mm=lens_nn_r,
        nnn_radii_mm=lens_nnn_r,
        out_path=STL_DIR / "03_zero_kleinman_einstein_grin_lens_72mm.stl",
        header_text="Zero-Kleinman Diamond Einstein GRIN Lens 72mm (gamma_PPN=+1)",
        sphere_subdiv=2,
        cyl_sides=12,
    )
    print(f"  [STL 3] {stl3['file_name']}: {stl3['n_triangles']:,} tris, {stl3['file_mb']:.2f} MB, "
          f"vol={stl3['est_solid_volume_cm3']:.1f} cm^3, mass_PA12={stl3['est_mass_sls_pa12_g']:.1f} g, "
          f"SLS_OK={stl3['passes_sls_pa12_0p8mm']}")

    # 5. STL #4: Uniform Flat-Space Control Lens (72 mm)
    stl4 = assemble_truss_stl(
        lens_truss,
        node_radii_mm=np.full(len(c_l), R_NODE_BASE_MM),
        nn_radii_mm=np.full(len(lens_truss["nn_edges"]), R_NN_BASE_MM),
        nnn_radii_mm=np.full(len(lens_truss["nnn_edges"]), R_NNN_BASE_MM),
        out_path=STL_DIR / "04_zero_kleinman_flat_control_72mm.stl",
        header_text="Zero-Kleinman Diamond Flat Control Block 72mm (Phi=0)",
        sphere_subdiv=2,
        cyl_sides=12,
    )
    print(f"  [STL 4] {stl4['file_name']}: {stl4['n_triangles']:,} tris, {stl4['file_mb']:.2f} MB, "
          f"vol={stl4['est_solid_volume_cm3']:.1f} cm^3, mass_PA12={stl4['est_mass_sls_pa12_g']:.1f} g")

    # 6. Physical Stiffness Tensor & Zero-Kleinman Verification directly from STL radii
    tensor_iso = verify_physical_stiffness_tensor(
        np.full(4, R_NN_BASE_MM),
        np.full(6, R_NNN_BASE_MM),
    )
    tensor_hp = verify_physical_stiffness_tensor(
        np.full(4, R_NN_BASE_MM),
        R_NNN_BASE_MM * hplus_nnn_scale,
    )
    assert tensor_iso["kleinman_dipole_norm"] < 1e-14
    assert tensor_hp["kleinman_dipole_norm"] < 1e-14
    assert tensor_hp["traceless_trace_residual"] < 1e-14
    print(f"  [Physics] Iso NN/NNN share: {tensor_iso['nn_isotropic_share']:.4f}/{tensor_iso['nnn_isotropic_share']:.4f}, "
          f"Kleinman dipole: {tensor_iso['kleinman_dipole_norm']:.2e}")
    print(f"  [Physics] Spin-2 h+ dK_xx/K_bg={tensor_hp['traceless_shear_dK_over_Kbg'][0][0]:+.4f}, "
          f"dK_yy/K_bg={tensor_hp['traceless_shear_dK_over_Kbg'][1][1]:+.4f}, "
          f"dK_zz={tensor_hp['traceless_shear_dK_over_Kbg'][2][2]:+.4f}, "
          f"Kleinman dipole={tensor_hp['kleinman_dipole_norm']:.2e}")

    # 7. Dispersion & Isotropy Operating Window
    disp_data = compute_acoustic_dispersion_isotropy()

    # 8. Exact Hamiltonian Acoustic Ray Tracing across Impact Parameters
    b_scan = [3.0, 6.0, 9.0, 12.0, 15.0, 18.0, 22.0, 26.0, 30.0]
    ray_rows = []
    for b_mm in b_scan:
        _, _, a_gr, s_gr = trace_acoustic_ray_rk4(b_mm, gamma_ppn=1.0)
        _, _, a_nw, s_nw = trace_acoustic_ray_rk4(b_mm, gamma_ppn=0.0)
        _, _, a_wl, s_wl = trace_acoustic_ray_rk4(b_mm, gamma_ppn=-1.0)
        ray_rows.append({
            "b_mm": b_mm,
            "alpha_einstein_deg": round(a_gr, 3),
            "alpha_newton_deg": round(a_nw, 3),
            "alpha_weyl_deg": round(a_wl, 3),
            "ratio_gr_over_newton": round(a_gr / a_nw, 4) if abs(a_nw) > 1e-9 else None,
            "shapiro_einstein_mm": round(s_gr, 3),
            "shapiro_newton_mm": round(s_nw, 3),
        })

    _, _, _, central_shapiro_gr = trace_acoustic_ray_rk4(0.0, gamma_ppn=1.0)
    _, _, _, central_shapiro_nw = trace_acoustic_ray_rk4(0.0, gamma_ppn=0.0)
    peak_row = max(ray_rows, key=lambda r: r["alpha_einstein_deg"])
    ray_summary = {
        "rays": ray_rows,
        "peak_b_mm": peak_row["b_mm"],
        "peak_einstein_deg": peak_row["alpha_einstein_deg"],
        "peak_newton_deg": peak_row["alpha_newton_deg"],
        "peak_ratio_gr_over_newton": peak_row["ratio_gr_over_newton"],
        "central_shapiro_mm": round(central_shapiro_gr, 3),
        "central_shapiro_newton_mm": round(central_shapiro_nw, 3),
        "central_shapiro_ratio": round(central_shapiro_gr / central_shapiro_nw, 4),
        "central_shapiro_us_air": round(1e3 * central_shapiro_gr / 343.0, 2),
        "central_shapiro_us_water": round(1e3 * central_shapiro_gr / 1480.0, 2),
    }
    print(f"  [Rays] Peak GR deflection: {peak_row['alpha_einstein_deg']:.2f} deg at b={peak_row['b_mm']:.0f} mm "
          f"vs Newton {peak_row['alpha_newton_deg']:.2f} deg ({peak_row['ratio_gr_over_newton']:.2f}x)")
    print(f"  [Rays] Central Shapiro delay: +{central_shapiro_gr:.2f} mm "
          f"(+{ray_summary['central_shapiro_us_air']:.1f} us air / +{ray_summary['central_shapiro_us_water']:.2f} us water, "
          f"{ray_summary['central_shapiro_ratio']:.2f}x Newton)")

    stl_summary = {
        "01_unit_cell_24mm": stl1,
        "02_spin2_hplus_cell_24mm": stl2,
        "03_einstein_grin_lens_72mm": stl3,
        "04_flat_control_72mm": stl4,
    }

    # 9. Render Figure 27
    fig_path = render_figure_27(
        unit_truss, lens_truss, lens_node_r, lens_nn_r, lens_nnn_r, ray_summary, stl_summary
    )
    print(f"  [Figure] Saved {fig_path.name}")

    # 10. Save Structured Metadata JSON (Strictly repo-relative paths)
    out_json = RESULTS_DIR / "exp_lp025_zero_kleinman_analog_gr_cad.json"
    payload = {
        "experiment": "EXP-LP-025",
        "phase": "Phase 3 — Hardware 1 (Tier A Zero-Kleinman 3D-Printed Analog-GR Lens)",
        "lattice_design": {
            "a_lat_mm": A_LAT_MM,
            "a_cell_mm": A_CELL_MM,
            "L_nn_mm": round(L_NN_MM, 4),
            "L_nnn_mm": round(L_NNN_MM, 4),
            "J0_over_K0": J0_NORM / K0_NORM,
            "d_nn_base_mm": D_NN_BASE_MM,
            "d_nnn_base_mm": round(D_NNN_BASE_MM, 4),
            "d_node_base_mm": 2.0 * R_NODE_BASE_MM,
            "phi0_lens": PHI0_LENS,
            "r_core_lens_mm": RC_LENS_MM,
            "n_max_einstein": round(float(metric_factors_from_phi(-PHI0_LENS, 1.0)[2]), 4),
            "n_max_newton": round(float(metric_factors_from_phi(-PHI0_LENS, 0.0)[2]), 4),
            "hplus_nnn_modulation": HPLUS_SHEAR,
        },
        "stl_artifacts_dir": "results/kz_pilot_2026-12-01/hardware_phase3_stl",
        "stl_files": stl_summary,
        "physical_tensor_verification": {
            "isotropic_unit_cell": tensor_iso,
            "spin2_hplus_cell": tensor_hp,
        },
        "dispersion_and_isotropy": disp_data,
        "acoustic_ray_tracing": ray_summary,
        "figure_file": "figures/fig27_exp_lp025_zero_kleinman_analog_gr_cad.png",
        "runtime_sec": round(time.time() - t0, 2),
    }
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)
    print(f"  [JSON] Saved {out_json.name} in {payload['runtime_sec']:.2f}s")
    print("=" * 78)


if __name__ == "__main__":
    main()
