"""Pure-geometry initial coordinates and molecular topologies for Rung 31 Stage A (v1.1).

All starting geometries are built strictly from universal covalent bond geometry
(tetrahedral sp3, planar sp2, standard covalent radii) with uniform R-H side-chain
capping matching Wolfenden et al. (1981) Table I exact chemical identities for the
14 neutral side chains, physiological pH 7.4 ions (ASP-, GLU-, LYS+, ARG+, HIP),
tertiary N-methylpyrrolidine for PRO (no spurious N-H), and dimethyl disulfide CSS.
Zero native PDB coordinates, zero protein fitting, zero neural models.
"""
from __future__ import annotations

import math
from typing import Any, Dict, List, Tuple

import numpy as np

ANG_TO_BOHR = 1.0 / 0.529177210903
BOHR_TO_ANG = 0.529177210903

ELEMENT_Z = {"H": 1, "C": 6, "N": 7, "O": 8, "P": 15, "S": 16}
ATOMIC_MASS = {1: 1.00784, 6: 12.011, 7: 14.007, 8: 15.999, 15: 30.974, 16: 32.06}

# Exact Wolfenden et al. (Biochemistry 1981, 20, 849-855, Table I) vapor-to-water
# hydration potentials (kcal/mol, 298 K) for the 14 unambiguous neutral side-chain
# R-H analogs (strictly post-hoc blind benchmark in Gate A4; NEVER used as model input!).
# Proline has no Table I entry; ionizable D/E/K/R are evaluated separately as physiological ions.
WOLFENDEN_NEUTRAL_14_KCAL = {
    "ALA": 1.94,    # methane (CH4)
    "VAL": 1.99,    # propane (C3H8)
    "LEU": 2.28,    # isobutane (i-C4H10)
    "ILE": 2.15,    # n-butane (n-C4H10)
    "PHE": -0.76,   # toluene (C6H5CH3)
    "TYR": -6.11,   # p-cresol (HO-C6H4-CH3)
    "TRP": -5.88,   # 3-methylindole (C9H9N)
    "CYS": -1.24,   # methanethiol (CH3SH)
    "MET": -1.48,   # ethyl methyl sulfide (CH3SCH2CH3)
    "SER": -5.06,   # methanol (CH3OH)
    "THR": -4.88,   # ethanol (CH3CH2OH)
    "ASN": -9.68,   # acetamide (CH3CONH2)
    "GLN": -9.38,   # propionamide (CH3CH2CONH2)
    "HIS": -10.27,  # 4-methylimidazole (C4H6N2)
}

NEUTRAL_14_ORDER = (
    "ALA", "VAL", "LEU", "ILE", "PHE", "TYR", "TRP",
    "CYS", "MET", "SER", "THR", "ASN", "GLN", "HIS",
)
IONIC_4_ORDER = ("ASP", "GLU", "LYS", "ARG")


def _unit(v: np.ndarray) -> np.ndarray:
    n = float(np.linalg.norm(v))
    if n < 1e-12:
        raise ValueError("Degenerate zero vector in geometry builder")
    return v / n


def place_atom(
    p1: np.ndarray, p2: np.ndarray, p3: np.ndarray,
    bond_len: float, angle_deg: float, dihedral_deg_val: float,
) -> np.ndarray:
    """Place atom D at distance `bond_len` from C=p3, angle B-C-D=`angle_deg`,
    and exact IUPAC dihedral A-B-C-D=`dihedral_deg_val` (A=p1, B=p2, C=p3), in Angstroms."""
    bc = _unit(p3 - p2)
    ab = p2 - p1
    n = np.cross(ab, bc)
    if float(np.linalg.norm(n)) < 1e-9:
        ref = np.array([0.0, 0.0, 1.0]) if abs(bc[2]) < 0.9 else np.array([1.0, 0.0, 0.0])
        n = np.cross(ref, bc)
    n = _unit(n)
    m = np.cross(n, bc)
    th = math.radians(angle_deg)
    ph = math.radians(dihedral_deg_val)
    d_vec = (
        -math.cos(th) * bc
        + math.sin(th) * (math.cos(ph) * m + math.sin(ph) * n)
    )
    return p3 + bond_len * d_vec


def dihedral_deg(p1: np.ndarray, p2: np.ndarray, p3: np.ndarray, p4: np.ndarray) -> float:
    b0 = p1 - p2
    b1 = _unit(p3 - p2)
    b2 = p4 - p3
    v = b0 - np.dot(b0, b1) * b1
    w = b2 - np.dot(b2, b1) * b1
    x = float(np.dot(v, w))
    y = float(np.dot(np.cross(b1, v), w))
    return math.degrees(math.atan2(y, x))


def angle_deg_3pt(p1: np.ndarray, p2: np.ndarray, p3: np.ndarray) -> float:
    u = _unit(p1 - p2)
    v = _unit(p3 - p2)
    return math.degrees(math.acos(max(-1.0, min(1.0, float(np.dot(u, v))))))


def rotate_about_axis(pts: np.ndarray, origin: np.ndarray, axis: np.ndarray, angle_deg: float) -> np.ndarray:
    u = _unit(axis)
    th = math.radians(angle_deg)
    c, s = math.cos(th), math.sin(th)
    rel = pts - origin[None, :]
    return (
        origin[None, :]
        + rel * c
        + np.cross(u[None, :], rel) * s
        + np.outer(rel @ u, u) * (1.0 - c)
    )


class MolBuilder:
    """Deterministic Z-matrix / Cartesian molecular graph builder (Angstroms)."""
    def __init__(self, name: str, charge: int = 0, mult: int = 1):
        self.name = name
        self.charge = int(charge)
        self.mult = int(mult)
        self.syms: List[str] = []
        self.xyz: List[np.ndarray] = []
        self.bonds: List[Tuple[int, int]] = []

    def add(self, sym: str, pos: Any, bond_to: int | None = None) -> int:
        idx = len(self.syms)
        self.syms.append(sym)
        self.xyz.append(np.asarray(pos, dtype=np.float64).copy())
        if bond_to is not None:
            self.bonds.append((min(bond_to, idx), max(bond_to, idx)))
        return idx

    def bond(self, i: int, j: int) -> None:
        pair = (min(i, j), max(i, j))
        if pair not in self.bonds:
            self.bonds.append(pair)

    def place(self, sym: str, i1: int, i2: int, i3: int, r: float, ang: float, dih: float) -> int:
        p = place_atom(self.xyz[i1], self.xyz[i2], self.xyz[i3], r, ang, dih)
        return self.add(sym, p, bond_to=i3)

    def add_methyl_H(self, c_idx: int, parent_idx: int, ref_idx: int, base_dih: float = 60.0, r_ch: float = 1.09) -> List[int]:
        return [
            self.place("H", ref_idx, parent_idx, c_idx, r_ch, 109.47, base_dih + 120.0 * k)
            for k in range(3)
        ]

    def add_ch2_H(self, c_idx: int, prev_idx: int, next_idx: int, r_ch: float = 1.09) -> List[int]:
        u1 = _unit(self.xyz[prev_idx] - self.xyz[c_idx])
        u2 = _unit(self.xyz[next_idx] - self.xyz[c_idx])
        bis = _unit(-(u1 + u2))
        nrm = _unit(np.cross(u1, u2))
        half = math.radians(109.47 / 2.0)
        h1 = self.add("H", self.xyz[c_idx] + r_ch * (math.cos(half) * bis + math.sin(half) * nrm), bond_to=c_idx)
        h2 = self.add("H", self.xyz[c_idx] + r_ch * (math.cos(half) * bis - math.sin(half) * nrm), bond_to=c_idx)
        return [h1, h2]

    def add_ch_H(self, c_idx: int, n1: int, n2: int, n3: int, r_ch: float = 1.09) -> int:
        u = _unit(self.xyz[n1] - self.xyz[c_idx]) + _unit(self.xyz[n2] - self.xyz[c_idx]) + _unit(self.xyz[n3] - self.xyz[c_idx])
        return self.add("H", self.xyz[c_idx] - r_ch * _unit(u), bond_to=c_idx)

    def build(self, extra: Dict[str, Any] | None = None) -> Dict[str, Any]:
        xyz_ang = np.asarray(self.xyz, dtype=np.float64)
        Z = np.asarray([ELEMENT_Z[s] for s in self.syms], dtype=np.float64)
        n_elec = int(round(float(np.sum(Z)))) - self.charge
        n_unp = self.mult - 1
        assert (n_elec + n_unp) % 2 == 0 and n_elec >= n_unp, (
            f"{self.name}: invalid electron count {n_elec} for mult={self.mult}"
        )
        n = len(Z)
        for i in range(n):
            for j in range(i + 1, n):
                d = float(np.linalg.norm(xyz_ang[i] - xyz_ang[j]))
                assert d > 0.65, f"{self.name}: clash atoms {i}({self.syms[i]})-{j}({self.syms[j]}) d={d:.3f} A"
        for i, j in self.bonds:
            d = float(np.linalg.norm(xyz_ang[i] - xyz_ang[j]))
            assert 0.70 <= d <= 2.30, f"{self.name}: bad bond {i}({self.syms[i]})-{j}({self.syms[j]}) d={d:.3f} A"
        out: Dict[str, Any] = {
            "name": self.name,
            "symbols": list(self.syms),
            "Z": Z,
            "xyz_ang": xyz_ang,
            "xyz_bohr": xyz_ang * ANG_TO_BOHR,
            "charge": self.charge,
            "mult": self.mult,
            "bonds": sorted(self.bonds),
        }
        if extra:
            out.update(extra)
        return out


# =============================================================================
# Block 2: Water Monomer, Dimer (Fixed R_OO Angular Scan), Cyclic Trimer/Tetramer
# =============================================================================

def build_h2o() -> Dict[str, Any]:
    m = MolBuilder("H2O")
    r_oh = 0.957
    half = math.radians(104.5 / 2.0)
    o = m.add("O", [0.0, 0.0, 0.0])
    m.add("H", [r_oh * math.cos(half), r_oh * math.sin(half), 0.0], bond_to=o)
    m.add("H", [r_oh * math.cos(half), -r_oh * math.sin(half), 0.0], bond_to=o)
    return m.build({"hb_donor_h": 1, "hb_acc_o": 0})


def build_h2o_dimer(r_oo: float = 2.95, donor_tilt_deg: float = 0.0) -> Dict[str, Any]:
    """Canonical Cs water dimer holding R_OO = |O2 - O1| STRICTLY FIXED at `r_oo`.
    `donor_tilt_deg = 0` gives linear O1-H1...O2 (180 deg); positive tilt rotates the
    donor water molecule rigidly about O1 in the xy plane so R_OO stays identically `r_oo`."""
    m = MolBuilder("H2O_dimer")
    r_oh = 0.957
    ang_w = math.radians(104.5)
    tilt = math.radians(donor_tilt_deg)
    # Donor water rotated about O1=(0,0,0) by +tilt (H1 moves off the +x O1->O2 axis)
    o1 = m.add("O", [0.0, 0.0, 0.0])
    h1 = m.add("H", [r_oh * math.cos(tilt), r_oh * math.sin(tilt), 0.0], bond_to=o1)
    m.add("H", [r_oh * math.cos(tilt + ang_w), r_oh * math.sin(tilt + ang_w), 0.0], bond_to=o1)
    # Acceptor O2 fixed at (r_oo, 0, 0) regardless of donor_tilt_deg!
    o2_pos = np.array([float(r_oo), 0.0, 0.0])
    o2 = m.add("O", o2_pos)
    bis_dir = _unit(np.array([math.cos(math.radians(-55.0)), math.sin(math.radians(-55.0)), 0.0]))
    perp_z = np.array([0.0, 0.0, 1.0])
    half = math.radians(104.5 / 2.0)
    m.add("H", o2_pos + r_oh * (math.cos(half) * bis_dir + math.sin(half) * perp_z), bond_to=o2)
    m.add("H", o2_pos + r_oh * (math.cos(half) * bis_dir - math.sin(half) * perp_z), bond_to=o2)
    built = m.build({
        "frag_a": [0, 1, 2],
        "frag_b": [3, 4, 5],
        "hb_pair": (h1, o2),
        "oo_pair": (o1, o2),
        "r_oo_ang": float(r_oo),
        "donor_tilt_deg": float(donor_tilt_deg),
        "angle_OHO_deg": angle_deg_3pt(m.xyz[o1], m.xyz[h1], m.xyz[o2]),
    })
    return built


def build_h2o_cyclic(n_waters: int) -> Dict[str, Any]:
    """Cyclic homodromic (H2O)_n ring (n=3 trimer, n=4 tetramer) with alternating out-of-plane free H."""
    assert n_waters in (3, 4)
    m = MolBuilder(f"H2O_{n_waters}")
    r_oo = 2.85 if n_waters == 3 else 2.78
    R_ring = r_oo / (2.0 * math.sin(math.pi / n_waters))
    r_oh = 0.96
    frags: List[List[int]] = []
    o_pos = [
        np.array([R_ring * math.cos(2.0 * math.pi * k / n_waters),
                  R_ring * math.sin(2.0 * math.pi * k / n_waters), 0.0])
        for k in range(n_waters)
    ]
    for k in range(n_waters):
        ok = o_pos[k]
        onext = o_pos[(k + 1) % n_waters]
        u_hb = _unit(onext - ok)
        o_idx = m.add("O", ok)
        h_hb = m.add("H", ok + r_oh * u_hb, bond_to=o_idx)
        rad = _unit(ok)
        sgn = 1.0 if (k % 2 == 0) else -1.0
        perp = _unit(rad - np.dot(rad, u_hb) * u_hb)
        z_ax = np.array([0.0, 0.0, sgn])
        free_plane = _unit(0.55 * perp + 0.835 * z_ax)
        th = math.radians(105.0)
        u_free = math.cos(th) * u_hb + math.sin(th) * free_plane
        h_free = m.add("H", ok + r_oh * _unit(u_free), bond_to=o_idx)
        frags.append([o_idx, h_hb, h_free])
    return m.build({"frags": frags, "n_hbonds": n_waters})


# =============================================================================
# Block 3: Repeating Peptide Backbone (NMA, NMA-H2O, NMA-NMA, Ac-Gly/Ala-NHMe)
# =============================================================================

def build_nma(omega_deg: float = 180.0) -> Dict[str, Any]:
    """N-methylacetamide (CH3-CO-NH-CH3, 12 atoms): C_a1(0)-C(1)(=O2)-N(3)(Ca2=4, H_N=5) + 6 methyl H."""
    m = MolBuilder(f"NMA_w{int(round(omega_deg))}")
    ca1 = m.add("C", [-1.52, 0.0, 0.0])
    c = m.add("C", [0.0, 0.0, 0.0], bond_to=ca1)
    o = m.add("O", [0.62, 1.06, 0.0], bond_to=c)
    n = m.add("N", [0.67, -1.16, 0.0], bond_to=c)
    ca2 = m.place("C", ca1, c, n, 1.45, 121.5, omega_deg)
    h_n = m.place("H", ca1, c, n, 1.01, 119.5, omega_deg - 180.0)
    m.add_methyl_H(ca1, c, o, base_dih=60.0)
    m.add_methyl_H(ca2, n, c, base_dih=60.0)
    return m.build({
        "idx_ca1": ca1, "idx_c": c, "idx_o": o, "idx_n": n, "idx_hn": h_n, "idx_ca2": ca2,
        "omega_deg": omega_deg,
    })


def build_nma_nh_water(nma_xyz_ang: np.ndarray) -> Dict[str, Any]:
    """Trans-NMA (atoms 0..11) donating N-H to acceptor H2O (atoms 12..14)."""
    base = build_nma(180.0)
    m = MolBuilder("NMA_NH_H2O")
    for s, p in zip(base["symbols"], nma_xyz_ang):
        m.add(s, p)
    for a, b in base["bonds"]:
        m.bond(a, b)
    idx_n, idx_hn = base["idx_n"], base["idx_hn"]
    n_pos, h_pos = nma_xyz_ang[idx_n], nma_xyz_ang[idx_hn]
    u = _unit(h_pos - n_pos)
    o_pos = h_pos + 2.02 * u
    o_w = m.add("O", o_pos)
    ref = np.array([0.0, 0.0, 1.0]) if abs(u[2]) < 0.85 else np.array([1.0, 0.0, 0.0])
    v1 = _unit(np.cross(u, ref))
    v2 = _unit(np.cross(u, v1))
    bis = _unit(math.cos(math.radians(50.0)) * u + math.sin(math.radians(50.0)) * v1)
    half = math.radians(104.5 / 2.0)
    m.add("H", o_pos + 0.957 * (math.cos(half) * bis + math.sin(half) * v2), bond_to=o_w)
    m.add("H", o_pos + 0.957 * (math.cos(half) * bis - math.sin(half) * v2), bond_to=o_w)
    return m.build({"frag_a": list(range(12)), "frag_b": [12, 13, 14], "hb_pair": (idx_hn, o_w)})


def build_nma_co_water(nma_xyz_ang: np.ndarray) -> Dict[str, Any]:
    """Trans-NMA (atoms 0..11) accepting H2O (atoms 12..14) on carbonyl C=O lone pair."""
    base = build_nma(180.0)
    m = MolBuilder("NMA_CO_H2O")
    for s, p in zip(base["symbols"], nma_xyz_ang):
        m.add(s, p)
    for a, b in base["bonds"]:
        m.bond(a, b)
    idx_ca1, idx_c, idx_o = base["idx_ca1"], base["idx_c"], base["idx_o"]
    c_pos, o_pos, ca1_pos = nma_xyz_ang[idx_c], nma_xyz_ang[idx_o], nma_xyz_ang[idx_ca1]
    u_co = _unit(o_pos - c_pos)
    in_plane = _unit((ca1_pos - c_pos) - np.dot(ca1_pos - c_pos, u_co) * u_co)
    u_lp = _unit(math.cos(math.radians(35.0)) * u_co + math.sin(math.radians(35.0)) * in_plane)
    h_w1 = o_pos + 1.98 * u_lp
    o_w_pos = h_w1 + 0.957 * u_lp
    o_w = m.add("O", o_w_pos)
    h1 = m.add("H", h_w1, bond_to=o_w)
    perp = _unit(np.cross(u_lp, np.array([0.0, 0.0, 1.0])))
    th = math.radians(104.5)
    u_h2 = math.cos(th) * (-u_lp) + math.sin(th) * perp
    m.add("H", o_w_pos + 0.957 * _unit(u_h2), bond_to=o_w)
    return m.build({"frag_a": list(range(12)), "frag_b": [12, 13, 14], "hb_pair": (h1, idx_o)})


def build_nma_dimer(nma_xyz_ang: np.ndarray) -> Dict[str, Any]:
    """Trans-NMA(donor N-H) ... O'=C'(acceptor NMA) linear peptide H-bond dimer (24 atoms)."""
    base = build_nma(180.0)
    m = MolBuilder("NMA_dimer")
    for s, p in zip(base["symbols"], nma_xyz_ang):
        m.add(s, p)
    for a, b in base["bonds"]:
        m.bond(a, b)
    idx_c, idx_o, idx_n, idx_hn = base["idx_c"], base["idx_o"], base["idx_n"], base["idx_hn"]
    u_nh = _unit(nma_xyz_ang[idx_hn] - nma_xyz_ang[idx_n])
    o2_target = nma_xyz_ang[idx_hn] + 2.02 * u_nh
    o_loc, c_loc, n_loc = nma_xyz_ang[idx_o], nma_xyz_ang[idx_c], nma_xyz_ang[idx_n]
    x2 = _unit(c_loc - o_loc)
    y2 = _unit((n_loc - c_loc) - np.dot(n_loc - c_loc, x2) * x2)
    z2 = np.cross(x2, y2)
    don_plane_n = _unit(np.cross(nma_xyz_ang[idx_c] - nma_xyz_ang[idx_n], u_nh))
    x_t = u_nh
    y_t = don_plane_n
    z_t = np.cross(x_t, y_t)
    R_align = np.column_stack([x_t, y_t, z_t]) @ np.column_stack([x2, y2, z2]).T
    xyz2 = (nma_xyz_ang - o_loc[None, :]) @ R_align.T + o2_target[None, :]
    off = 12
    for s, p in zip(base["symbols"], xyz2):
        m.add(s, p)
    for a, b in base["bonds"]:
        m.bond(off + a, off + b)
    return m.build({"frag_a": list(range(12)), "frag_b": list(range(12, 24)), "hb_pair": (idx_hn, off + idx_o)})


def build_formamide_dimer() -> Dict[str, Any]:
    """Single-H-bond linear Formamide...Formamide dimer (12 atoms) for cross-molecule diffuse check."""
    f = MolBuilder("Formamide")
    c = f.add("C", [0.0, 0.0, 0.0])
    o = f.add("O", [0.0, 1.22, 0.0], bond_to=c)
    f.add("H", [-0.95, -0.55, 0.0], bond_to=c)
    n = f.add("N", [1.16, -0.68, 0.0], bond_to=c)
    h_trans = f.place("H", o, c, n, 1.01, 120.0, 180.0)
    f.place("H", o, c, n, 1.01, 120.0, 0.0)
    mon = f.build()
    xyz1 = mon["xyz_ang"]
    u_nh = _unit(xyz1[h_trans] - xyz1[n])
    o2_target = xyz1[h_trans] + 2.00 * u_nh
    x2 = _unit(xyz1[c] - xyz1[o])
    y2 = _unit((xyz1[n] - xyz1[c]) - np.dot(xyz1[n] - xyz1[c], x2) * x2)
    z2 = np.cross(x2, y2)
    x_t = u_nh
    y_t = np.array([0.0, 0.0, 1.0])
    z_t = np.cross(x_t, y_t)
    R = np.column_stack([x_t, y_t, z_t]) @ np.column_stack([x2, y2, z2]).T
    xyz2 = (xyz1 - xyz1[o][None, :]) @ R.T + o2_target[None, :]
    m = MolBuilder("Formamide_dimer")
    for s, p in zip(mon["symbols"], xyz1):
        m.add(s, p)
    for a, b in mon["bonds"]:
        m.bond(a, b)
    for s, p in zip(mon["symbols"], xyz2):
        m.add(s, p)
    for a, b in mon["bonds"]:
        m.bond(6 + a, 6 + b)
    return m.build({"frag_a": list(range(6)), "frag_b": list(range(6, 12)), "hb_pair": (h_trans, 6 + o)})


def build_dipeptide(kind: str, phi_deg: float, psi_deg: float) -> Dict[str, Any]:
    """Build Ac-Gly-NHMe (19 atoms) or L-Ac-Ala-NHMe (22 atoms) at exact IUPAC (phi, psi)."""
    assert kind in ("GLY", "ALA")
    m = MolBuilder(f"Ac_{kind}_NHMe_p{int(phi_deg)}_s{int(psi_deg)}")
    c_me1 = m.add("C", [-2.40, 0.0, 0.0])
    c1 = m.add("C", [-0.89, 0.0, 0.0], bond_to=c_me1)
    o1 = m.add("O", [-0.28, 1.07, 0.0], bond_to=c1)
    n1 = m.add("N", [-0.22, -1.16, 0.0], bond_to=c1)
    ca = m.place("C", c_me1, c1, n1, 1.45, 121.5, 180.0)
    m.place("H", c_me1, c1, n1, 1.01, 119.5, 0.0)
    c2 = m.place("C", c1, n1, ca, 1.52, 111.2, phi_deg)
    n2 = m.place("N", n1, ca, c2, 1.34, 116.5, psi_deg)
    m.place("O", n1, ca, c2, 1.23, 120.5, psi_deg + 180.0)
    c_me2 = m.place("C", ca, c2, n2, 1.45, 121.5, 180.0)
    m.place("H", ca, c2, n2, 1.01, 119.5, 0.0)
    if kind == "ALA":
        cb = m.place("C", c1, n1, ca, 1.53, 110.5, phi_deg - 122.0)
        ha = m.place("H", c1, n1, ca, 1.09, 108.5, phi_deg + 120.0)
        m.add_methyl_H(cb, ca, n1, base_dih=60.0)
        chiral_idxs = (n1, c2, cb, ha)
    else:
        ha1 = m.place("H", c1, n1, ca, 1.09, 109.0, phi_deg - 121.0)
        ha2 = m.place("H", c1, n1, ca, 1.09, 109.0, phi_deg + 121.0)
        chiral_idxs = (n1, c2, ha1, ha2)
    m.add_methyl_H(c_me1, c1, o1, base_dih=60.0)
    m.add_methyl_H(c_me2, n2, c2, base_dih=60.0)
    return m.build({
        "kind": kind, "phi_deg": phi_deg, "psi_deg": psi_deg,
        "phi_idxs": (c1, n1, ca, c2), "psi_idxs": (n1, ca, c2, n2),
        "chiral_idxs": chiral_idxs,
    })


# =============================================================================
# Block 4: All 22 Uniform R-H Amino-Acid Species (Exact Wolfenden 1981 Table I)
# =============================================================================

def _build_alkane_chain(m: MolBuilder, n_carbons: int) -> List[int]:
    """Build all-trans zig-zag alkane carbon skeleton C0-C1-...-C_{n-1}."""
    cs = [m.add("C", [0.0, 0.0, 0.0])]
    if n_carbons >= 2:
        cs.append(m.add("C", [1.53, 0.0, 0.0], bond_to=cs[0]))
    if n_carbons >= 3:
        ang = math.radians(180.0 - 111.5)
        cs.append(m.add("C", [1.53 + 1.53 * math.cos(ang), 1.53 * math.sin(ang), 0.0], bond_to=cs[1]))
    for k in range(3, n_carbons):
        cs.append(m.place("C", cs[k - 3], cs[k - 2], cs[k - 1], 1.53, 111.5, 180.0))
    return cs


def build_amino_acid_sidechains() -> Dict[str, Dict[str, Any]]:
    """Construct all 22 physiological side-chain analogs with uniform R-H capping strictly from H, C, N, O, S."""
    mols: Dict[str, Dict[str, Any]] = {}

    # 1. GLY: H2 reference cap (2 atoms)
    m = MolBuilder("GLY")
    h0 = m.add("H", [0.0, 0.0, 0.0])
    h1 = m.add("H", [0.74, 0.0, 0.0], bond_to=h0)
    mols["GLY"] = m.build({"aa": "GLY", "analog": "H2", "water_site": (h0, h1, "aliphatic")})

    # 2. ALA: methane CH4 (5 atoms) - Wolfenden Table I
    m = MolBuilder("ALA")
    c0 = m.add("C", [0.0, 0.0, 0.0])
    tet = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]], float) / math.sqrt(3.0)
    hs = [m.add("H", 1.09 * v, bond_to=c0) for v in tet]
    mols["ALA"] = m.build({"aa": "ALA", "analog": "methane", "water_site": (c0, hs[0], "aliphatic")})

    # 3. VAL: propane CH3-CH2-CH3 (11 atoms) - Wolfenden Table I
    m = MolBuilder("VAL")
    c0, c1, c2 = _build_alkane_chain(m, 3)
    m.add_methyl_H(c0, c1, c2, base_dih=60.0)
    h_mid = m.add_ch2_H(c1, c0, c2)
    m.add_methyl_H(c2, c1, c0, base_dih=60.0)
    mols["VAL"] = m.build({"aa": "VAL", "analog": "propane", "water_site": (c1, h_mid[0], "aliphatic")})

    # 4. LEU: isobutane (CH3)3CH (14 atoms) - Wolfenden Table I
    m = MolBuilder("LEU")
    cb = m.add("C", [0.0, 0.0, 0.0])
    hb = m.add("H", [0.0, 0.0, 1.09], bond_to=cb)
    th_t = math.radians(109.47)
    cg = []
    for k in range(3):
        ph = math.radians(120.0 * k)
        pos = 1.53 * np.array([math.sin(th_t) * math.cos(ph), math.sin(th_t) * math.sin(ph), math.cos(th_t)])
        cg.append(m.add("C", pos, bond_to=cb))
    for k in range(3):
        m.add_methyl_H(cg[k], cb, hb, base_dih=60.0)
    mols["LEU"] = m.build({"aa": "LEU", "analog": "isobutane", "water_site": (cb, hb, "aliphatic")})

    # 5. ILE: n-butane CH3-CH2-CH2-CH3 (14 atoms, strictly distinct isomer from LEU!) - Wolfenden Table I
    m = MolBuilder("ILE")
    c0, c1, c2, c3 = _build_alkane_chain(m, 4)
    m.add_methyl_H(c0, c1, c2, base_dih=60.0)
    h_c1 = m.add_ch2_H(c1, c0, c2)
    m.add_ch2_H(c2, c1, c3)
    m.add_methyl_H(c3, c2, c1, base_dih=60.0)
    mols["ILE"] = m.build({"aa": "ILE", "analog": "n-butane", "water_site": (c1, h_c1[0], "aliphatic")})

    # 6. PRO: N-methylpyrrolidine C5H11N (17 atoms, tertiary N with NO spurious N-H donor!)
    m = MolBuilder("PRO")
    R5 = 1.50 / (2.0 * math.sin(math.pi / 5.0))
    ring_z = [0.22, -0.08, 0.04, -0.04, 0.08]
    ring = []
    for k, sym in enumerate(("N", "C", "C", "C", "C")):
        th = 2.0 * math.pi * k / 5.0
        ring.append(m.add(sym, [R5 * math.cos(th), R5 * math.sin(th), ring_z[k]]))
    for k in range(5):
        m.bond(ring[k], ring[(k + 1) % 5])
    # Equatorial N-methyl replacing backbone peptide carbon (so N is tertiary, 0 N-H!)
    u1 = _unit(m.xyz[ring[1]] - m.xyz[ring[0]])
    u2 = _unit(m.xyz[ring[4]] - m.xyz[ring[0]])
    bis_n = _unit(-(u1 + u2))
    nrm_n = _unit(np.cross(u1, u2))
    c_nme = m.add("C", m.xyz[ring[0]] + 1.46 * _unit(0.75 * bis_n + 0.66 * nrm_n), bond_to=ring[0])
    m.add_methyl_H(c_nme, ring[0], ring[1], base_dih=60.0)
    for k in range(1, 5):
        m.add_ch2_H(ring[k], ring[k - 1], ring[(k + 1) % 5])
    # Lone pair sits opposite the 3 C neighbors on tertiary N(0) -> acceptor_lp!
    mols["PRO"] = m.build({
        "aa": "PRO", "analog": "N-methylpyrrolidine",
        "water_site": (ring[0], ring[1], "tertiary_n_lp"),
        "lp_neighbors": (ring[1], ring[4], c_nme),
    })

    # 7. PHE: toluene C7H8 (15 atoms) - Wolfenden Table I
    m = MolBuilder("PHE")
    rc = 1.395
    ring = [m.add("C", [rc * math.cos(k * math.pi / 3.0), rc * math.sin(k * math.pi / 3.0), 0.0]) for k in range(6)]
    for k in range(6):
        m.bond(ring[k], ring[(k + 1) % 6])
    c_me = m.add("C", [rc + 1.51, 0.0, 0.0], bond_to=ring[0])
    for k in range(1, 6):
        m.add("H", [(rc + 1.085) * math.cos(k * math.pi / 3.0), (rc + 1.085) * math.sin(k * math.pi / 3.0), 0.0], bond_to=ring[k])
    m.add_methyl_H(c_me, ring[0], ring[1], base_dih=30.0)
    mols["PHE"] = m.build({"aa": "PHE", "analog": "toluene", "water_site": (ring[0], ring[3], "pi_face")})

    # 8. TYR: p-cresol C7H8O (16 atoms) - Wolfenden Table I
    m = MolBuilder("TYR")
    rc = 1.395
    ring = [m.add("C", [rc * math.cos(k * math.pi / 3.0), rc * math.sin(k * math.pi / 3.0), 0.0]) for k in range(6)]
    for k in range(6):
        m.bond(ring[k], ring[(k + 1) % 6])
    c_me = m.add("C", [rc + 1.51, 0.0, 0.0], bond_to=ring[0])
    o_h = m.add("O", [-(rc + 1.37), 0.0, 0.0], bond_to=ring[3])
    h_oh = m.place("H", ring[2], ring[3], o_h, 0.96, 109.5, 0.0)
    for k in (1, 2, 4, 5):
        m.add("H", [(rc + 1.085) * math.cos(k * math.pi / 3.0), (rc + 1.085) * math.sin(k * math.pi / 3.0), 0.0], bond_to=ring[k])
    m.add_methyl_H(c_me, ring[0], ring[1], base_dih=30.0)
    mols["TYR"] = m.build({"aa": "TYR", "analog": "p-cresol", "water_site": (o_h, h_oh, "donor")})

    # 9. TRP: 3-methylindole C9H9N (19 atoms) - Wolfenden Table I
    m = MolBuilder("TRP")
    hx = -1.40 * math.sqrt(3.0) / 2.0
    c_cd2 = m.add("C", [0.0, 0.70, 0.0])
    c_ce2 = m.add("C", [0.0, -0.70, 0.0], bond_to=c_cd2)
    c_cz2 = m.add("C", [hx, -1.40, 0.0], bond_to=c_ce2)
    c_ch2 = m.add("C", [2 * hx, -0.70, 0.0], bond_to=c_cz2)
    c_cz3 = m.add("C", [2 * hx, 0.70, 0.0], bond_to=c_ch2)
    c_ce3 = m.add("C", [hx, 1.40, 0.0], bond_to=c_cz3)
    m.bond(c_ce3, c_cd2)
    c_cg = m.add("C", [1.33, 1.13, 0.0], bond_to=c_cd2)
    c_cd1 = m.add("C", [2.15, 0.00, 0.0], bond_to=c_cg)
    n_e1 = m.add("N", [1.33, -1.13, 0.0], bond_to=c_ce2)
    m.bond(c_cd1, n_e1)
    u_cg = _unit(m.xyz[c_cg] - 0.5 * (m.xyz[c_cd2] + m.xyz[c_cd1]))
    c_me = m.add("C", m.xyz[c_cg] + 1.50 * u_cg, bond_to=c_cg)
    b_ctr = np.array([hx, 0.0, 0.0])
    for ci in (c_cz2, c_ch2, c_cz3, c_ce3):
        m.add("H", m.xyz[ci] + 1.085 * _unit(m.xyz[ci] - b_ctr), bond_to=ci)
    p_ctr = np.array([0.96, 0.0, 0.0])
    m.add("H", m.xyz[c_cd1] + 1.085 * _unit(m.xyz[c_cd1] - p_ctr), bond_to=c_cd1)
    h_ne1 = m.add("H", m.xyz[n_e1] + 1.01 * _unit(m.xyz[n_e1] - p_ctr), bond_to=n_e1)
    m.add_methyl_H(c_me, c_cg, c_cd1, base_dih=30.0)
    mols["TRP"] = m.build({"aa": "TRP", "analog": "3-methylindole", "water_site": (n_e1, h_ne1, "donor")})

    # 10. CYS: methanethiol CH3SH (6 atoms) - Wolfenden Table I
    m = MolBuilder("CYS")
    c0 = m.add("C", [0.0, 0.0, 0.0])
    s0 = m.add("S", [1.82, 0.0, 0.0], bond_to=c0)
    ang_s = math.radians(180.0 - 96.5)
    hs = m.add("H", [1.82 + 1.34 * math.cos(ang_s), 1.34 * math.sin(ang_s), 0.0], bond_to=s0)
    m.add_methyl_H(c0, s0, hs, base_dih=60.0)
    mols["CYS"] = m.build({"aa": "CYS", "analog": "methanethiol", "water_site": (s0, hs, "donor")})

    # 11. CSS: dimethyl disulfide CH3-S-S-CH3 (10 atoms)
    m = MolBuilder("CSS")
    c1 = m.add("C", [-1.82, 0.0, 0.0])
    s1 = m.add("S", [0.0, 0.0, 0.0], bond_to=c1)
    ang_ss = math.radians(180.0 - 103.0)
    s2 = m.add("S", [2.05 * math.cos(ang_ss), 2.05 * math.sin(ang_ss), 0.0], bond_to=s1)
    c2 = m.place("C", c1, s1, s2, 1.82, 103.0, 85.0)
    m.add_methyl_H(c1, s1, s2, base_dih=60.0)
    m.add_methyl_H(c2, s2, s1, base_dih=60.0)
    mols["CSS"] = m.build({
        "aa": "CSS", "analog": "dimethyl_disulfide", "ss_pair": (s1, s2),
        "water_site": (s1, c1, "sulfur_lp"), "lp_neighbors": (c1, s2),
    })

    # 12. MET: ethyl methyl sulfide CH3-S-CH2-CH3 (12 atoms) - Wolfenden Table I
    # Out-of-plane sulfur lone pair approach (NOT repulsive in-plane C-S extension!)
    m = MolBuilder("MET")
    c0 = m.add("C", [-1.82, 0.0, 0.0])
    s0 = m.add("S", [0.0, 0.0, 0.0], bond_to=c0)
    ang_m = math.radians(180.0 - 99.0)
    c1 = m.add("C", [1.82 * math.cos(ang_m), 1.82 * math.sin(ang_m), 0.0], bond_to=s0)
    c2 = m.place("C", c0, s0, c1, 1.53, 113.0, 180.0)
    m.add_methyl_H(c0, s0, c1, base_dih=60.0)
    m.add_ch2_H(c1, s0, c2)
    m.add_methyl_H(c2, c1, s0, base_dih=60.0)
    mols["MET"] = m.build({
        "aa": "MET", "analog": "ethyl_methyl_sulfide",
        "water_site": (s0, c0, "sulfur_lp"), "lp_neighbors": (c0, c1),
    })

    # 13. SER: methanol CH3OH (6 atoms) - Wolfenden Table I
    m = MolBuilder("SER")
    c0 = m.add("C", [0.0, 0.0, 0.0])
    o0 = m.add("O", [1.43, 0.0, 0.0], bond_to=c0)
    ang_o = math.radians(180.0 - 108.5)
    ho = m.add("H", [1.43 + 0.96 * math.cos(ang_o), 0.96 * math.sin(ang_o), 0.0], bond_to=o0)
    m.add_methyl_H(c0, o0, ho, base_dih=60.0)
    mols["SER"] = m.build({"aa": "SER", "analog": "methanol", "water_site": (o0, ho, "donor")})

    # 14. THR: ethanol CH3-CH2-OH (9 atoms) - Wolfenden Table I
    m = MolBuilder("THR")
    c0 = m.add("C", [0.0, 0.0, 0.0])
    c1 = m.add("C", [1.53, 0.0, 0.0], bond_to=c0)
    ang = math.radians(180.0 - 109.5)
    o0 = m.add("O", [1.53 + 1.43 * math.cos(ang), 1.43 * math.sin(ang), 0.0], bond_to=c1)
    ho = m.place("H", c0, c1, o0, 0.96, 108.5, 180.0)
    m.add_methyl_H(c0, c1, o0, base_dih=60.0)
    m.add_ch2_H(c1, c0, o0)
    mols["THR"] = m.build({"aa": "THR", "analog": "ethanol", "water_site": (o0, ho, "donor")})

    # 15. ASN: acetamide CH3-CONH2 (9 atoms) - Wolfenden Table I (carbonyl acceptor H-bond!)
    m = MolBuilder("ASN")
    c0 = m.add("C", [-1.52, 0.0, 0.0])
    c1 = m.add("C", [0.0, 0.0, 0.0], bond_to=c0)
    o0 = m.add("O", [0.62, 1.07, 0.0], bond_to=c1)
    n0 = m.add("N", [0.68, -1.16, 0.0], bond_to=c1)
    m.place("H", o0, c1, n0, 1.01, 120.0, 180.0)
    m.place("H", o0, c1, n0, 1.01, 120.0, 0.0)
    m.add_methyl_H(c0, c1, o0, base_dih=60.0)
    mols["ASN"] = m.build({"aa": "ASN", "analog": "acetamide", "water_site": (c1, o0, "carbonyl_acc"), "acc_ref": c0})

    # 16. GLN: propionamide CH3-CH2-CONH2 (12 atoms) - Wolfenden Table I
    m = MolBuilder("GLN")
    c0, c1, c2 = _build_alkane_chain(m, 3)
    o0 = m.place("O", c0, c1, c2, 1.23, 121.0, 0.0)
    n0 = m.place("N", c0, c1, c2, 1.35, 116.0, 180.0)
    m.place("H", o0, c2, n0, 1.01, 120.0, 180.0)
    m.place("H", o0, c2, n0, 1.01, 120.0, 0.0)
    m.add_methyl_H(c0, c1, c2, base_dih=60.0)
    m.add_ch2_H(c1, c0, c2)
    mols["GLN"] = m.build({"aa": "GLN", "analog": "propionamide", "water_site": (c2, o0, "carbonyl_acc"), "acc_ref": c1})

    # 17. ASP-: acetate anion CH3-COO- (7 atoms, charge=-1)
    m = MolBuilder("ASP", charge=-1)
    c0 = m.add("C", [-1.52, 0.0, 0.0])
    c1 = m.add("C", [0.0, 0.0, 0.0], bond_to=c0)
    o1 = m.add("O", [0.63, 1.09, 0.0], bond_to=c1)
    m.add("O", [0.63, -1.09, 0.0], bond_to=c1)
    m.add_methyl_H(c0, c1, o1, base_dih=60.0)
    mols["ASP"] = m.build({"aa": "ASP", "analog": "acetate_anion", "water_site": (c1, o1, "anion_acc")})

    # 18. GLU-: propionate anion CH3-CH2-COO- (10 atoms, charge=-1)
    m = MolBuilder("GLU", charge=-1)
    c0, c1, c2 = _build_alkane_chain(m, 3)
    o1 = m.place("O", c0, c1, c2, 1.26, 117.5, 0.0)
    m.place("O", c0, c1, c2, 1.26, 117.5, 180.0)
    m.add_methyl_H(c0, c1, c2, base_dih=60.0)
    m.add_ch2_H(c1, c0, c2)
    mols["GLU"] = m.build({"aa": "GLU", "analog": "propionate_anion", "water_site": (c2, o1, "anion_acc")})

    # 19. LYS+: n-butylammonium cation CH3-(CH2)3-NH3+ (17 atoms, charge=+1)
    m = MolBuilder("LYS", charge=+1)
    c0, c1, c2, c3 = _build_alkane_chain(m, 4)
    n0 = m.place("N", c1, c2, c3, 1.49, 111.5, 180.0)
    hns = [m.place("H", c2, c3, n0, 1.02, 109.5, 60.0 + 120.0 * k) for k in range(3)]
    m.add_methyl_H(c0, c1, c2, base_dih=60.0)
    m.add_ch2_H(c1, c0, c2)
    m.add_ch2_H(c2, c1, c3)
    m.add_ch2_H(c3, c2, n0)
    mols["LYS"] = m.build({"aa": "LYS", "analog": "n-butylammonium_cation", "water_site": (n0, hns[1], "cation_don")})

    # 20. ARG+: n-propylguanidinium cation CH3-CH2-CH2-NH-C(NH2)2+ (19 atoms, charge=+1)
    m = MolBuilder("ARG", charge=+1)
    c0, c1, c2 = _build_alkane_chain(m, 3)
    ne = m.place("N", c0, c1, c2, 1.46, 112.0, 180.0)
    cz = m.place("C", c1, c2, ne, 1.33, 123.0, 180.0)
    m.place("H", c1, c2, ne, 1.01, 118.5, 0.0)
    nh1 = m.place("N", c2, ne, cz, 1.33, 120.0, 180.0)
    nh2 = m.place("N", c2, ne, cz, 1.33, 120.0, 0.0)
    hh11 = m.place("H", ne, cz, nh1, 1.01, 120.0, 180.0)
    m.place("H", ne, cz, nh1, 1.01, 120.0, 0.0)
    m.place("H", ne, cz, nh2, 1.01, 120.0, 180.0)
    m.place("H", ne, cz, nh2, 1.01, 120.0, 0.0)
    m.add_methyl_H(c0, c1, c2, base_dih=60.0)
    m.add_ch2_H(c1, c0, c2)
    m.add_ch2_H(c2, c1, ne)
    mols["ARG"] = m.build({"aa": "ARG", "analog": "n-propylguanidinium_cation", "water_site": (nh1, hh11, "cation_don")})

    # 21. HIS: neutral 4-methylimidazole (Nε2-H tautomer, 12 atoms, charge=0) - Wolfenden Table I
    # Note: N3(4) unprotonated lone-pair acceptor is the strongest H-bond site (like pyridine N)!
    m = MolBuilder("HIS", charge=0)
    R5 = 1.37 / (2.0 * math.sin(math.pi / 5.0))
    syms5 = ("C", "C", "N", "C", "N")
    r5 = [m.add(s, [R5 * math.cos(2 * math.pi * k / 5.0), R5 * math.sin(2 * math.pi * k / 5.0), 0.0]) for k, s in enumerate(syms5)]
    for k in range(5):
        m.bond(r5[k], r5[(k + 1) % 5])
    c_me = m.add("C", m.xyz[r5[0]] + 1.50 * _unit(m.xyz[r5[0]]), bond_to=r5[0])
    m.add("H", m.xyz[r5[1]] + 1.08 * _unit(m.xyz[r5[1]]), bond_to=r5[1])
    h_ne = m.add("H", m.xyz[r5[2]] + 1.01 * _unit(m.xyz[r5[2]]), bond_to=r5[2])
    m.add("H", m.xyz[r5[3]] + 1.08 * _unit(m.xyz[r5[3]]), bond_to=r5[3])
    m.add_methyl_H(c_me, r5[0], r5[1], base_dih=30.0)
    mols["HIS"] = m.build({"aa": "HIS", "analog": "4-methylimidazole", "water_site": (r5[2], h_ne, "donor")})

    # 22. HIP: protonated 4-methylimidazolium+ (13 atoms, charge=+1)
    m = MolBuilder("HIP", charge=+1)
    r5 = [m.add(s, [R5 * math.cos(2 * math.pi * k / 5.0), R5 * math.sin(2 * math.pi * k / 5.0), 0.0]) for k, s in enumerate(syms5)]
    for k in range(5):
        m.bond(r5[k], r5[(k + 1) % 5])
    c_me = m.add("C", m.xyz[r5[0]] + 1.50 * _unit(m.xyz[r5[0]]), bond_to=r5[0])
    m.add("H", m.xyz[r5[1]] + 1.08 * _unit(m.xyz[r5[1]]), bond_to=r5[1])
    h_ne = m.add("H", m.xyz[r5[2]] + 1.01 * _unit(m.xyz[r5[2]]), bond_to=r5[2])
    m.add("H", m.xyz[r5[3]] + 1.08 * _unit(m.xyz[r5[3]]), bond_to=r5[3])
    m.add("H", m.xyz[r5[4]] + 1.01 * _unit(m.xyz[r5[4]]), bond_to=r5[4])
    m.add_methyl_H(c_me, r5[0], r5[1], base_dih=30.0)
    mols["HIP"] = m.build({"aa": "HIP", "analog": "4-methylimidazolium_cation", "water_site": (r5[2], h_ne, "cation_don")})

    return mols


def attach_water_probe(mol_spec: Dict[str, Any], opt_xyz_ang: np.ndarray) -> Dict[str, Any]:
    """Attach one canonical H2O probe to an optimized side-chain geometry."""
    a_idx, b_idx, mode = mol_spec["water_site"]
    n_a = len(mol_spec["symbols"])
    m = MolBuilder(f"{mol_spec['name']}_H2O", charge=mol_spec["charge"], mult=mol_spec["mult"])
    for s, p in zip(mol_spec["symbols"], opt_xyz_ang):
        m.add(s, p)
    for i, j in mol_spec["bonds"]:
        m.bond(i, j)

    pa, pb = opt_xyz_ang[a_idx], opt_xyz_ang[b_idx]
    r_oh = 0.957
    half = math.radians(104.5 / 2.0)

    if mode in ("donor", "cation_don"):
        u = _unit(pb - pa)
        dist = 1.80 if mode == "cation_don" else 2.05
        o_pos = pb + dist * u
        ref = np.array([0.0, 0.0, 1.0]) if abs(u[2]) < 0.85 else np.array([1.0, 0.0, 0.0])
        v1 = _unit(np.cross(u, ref))
        v2 = _unit(np.cross(u, v1))
        o_w = m.add("O", o_pos)
        m.add("H", o_pos + r_oh * (math.cos(half) * u + math.sin(half) * v2), bond_to=o_w)
        m.add("H", o_pos + r_oh * (math.cos(half) * u - math.sin(half) * v2), bond_to=o_w)
        hb_pair = (b_idx, o_w)
    elif mode == "anion_acc":
        u = _unit(pb - pa)
        h1_pos = pb + 1.80 * u
        o_pos = h1_pos + r_oh * u
        ref = np.array([0.0, 0.0, 1.0]) if abs(u[2]) < 0.85 else np.array([1.0, 0.0, 0.0])
        v1 = _unit(np.cross(u, ref))
        o_w = m.add("O", o_pos)
        h1 = m.add("H", h1_pos, bond_to=o_w)
        th = math.radians(104.5)
        m.add("H", o_pos + r_oh * _unit(math.cos(th) * (-u) + math.sin(th) * v1), bond_to=o_w)
        hb_pair = (h1, b_idx)
    elif mode == "carbonyl_acc":
        # Carbonyl C(a)=O(b) lone pair tilted 35 deg toward alkyl C (acc_ref)
        u_co = _unit(pb - pa)
        p_ref = opt_xyz_ang[mol_spec["acc_ref"]]
        in_plane = _unit((p_ref - pa) - np.dot(p_ref - pa, u_co) * u_co)
        u = _unit(math.cos(math.radians(35.0)) * u_co + math.sin(math.radians(35.0)) * in_plane)
        h1_pos = pb + 1.98 * u
        o_pos = h1_pos + r_oh * u
        ref = np.array([0.0, 0.0, 1.0]) if abs(u[2]) < 0.85 else np.array([1.0, 0.0, 0.0])
        v1 = _unit(np.cross(u, ref))
        o_w = m.add("O", o_pos)
        h1 = m.add("H", h1_pos, bond_to=o_w)
        th = math.radians(104.5)
        m.add("H", o_pos + r_oh * _unit(math.cos(th) * (-u) + math.sin(th) * v1), bond_to=o_w)
        hb_pair = (h1, b_idx)
    elif mode == "tertiary_n_lp":
        # Tertiary amine N(a): tetrahedral lone pair points opposite sum of 3 C-N unit vectors!
        n1, n2, n3 = mol_spec["lp_neighbors"]
        u_sum = _unit(opt_xyz_ang[n1] - pa) + _unit(opt_xyz_ang[n2] - pa) + _unit(opt_xyz_ang[n3] - pa)
        u = _unit(-u_sum)
        h1_pos = pa + 2.00 * u
        o_pos = h1_pos + r_oh * u
        ref = np.array([0.0, 0.0, 1.0]) if abs(u[2]) < 0.85 else np.array([1.0, 0.0, 0.0])
        v1 = _unit(np.cross(u, ref))
        o_w = m.add("O", o_pos)
        h1 = m.add("H", h1_pos, bond_to=o_w)
        th = math.radians(104.5)
        m.add("H", o_pos + r_oh * _unit(math.cos(th) * (-u) + math.sin(th) * v1), bond_to=o_w)
        hb_pair = (h1, a_idx)
    elif mode == "sulfur_lp":
        # Divalent sulfur S(a) with neighbors (n1, n2): tetrahedral lone pairs sit OUT-OF-PLANE
        # (~55 deg perpendicular to the n1-S-n2 plane, tilted away from the n1+n2 bisector)!
        n1, n2 = mol_spec["lp_neighbors"]
        u1 = _unit(opt_xyz_ang[n1] - pa)
        u2 = _unit(opt_xyz_ang[n2] - pa)
        bis = _unit(-(u1 + u2))
        nrm = _unit(np.cross(u1, u2))
        u = _unit(math.cos(math.radians(55.0)) * bis + math.sin(math.radians(55.0)) * nrm)
        h1_pos = pa + 2.45 * u
        o_pos = h1_pos + r_oh * u
        v1 = _unit(u1 - np.dot(u1, u) * u)
        o_w = m.add("O", o_pos)
        h1 = m.add("H", h1_pos, bond_to=o_w)
        th = math.radians(104.5)
        m.add("H", o_pos + r_oh * _unit(math.cos(th) * (-u) + math.sin(th) * v1), bond_to=o_w)
        hb_pair = (h1, a_idx)
    elif mode == "pi_face":
        ring_ctr = 0.5 * (pa + pb)
        nrm = _unit(np.cross(opt_xyz_ang[1] - opt_xyz_ang[0], opt_xyz_ang[2] - opt_xyz_ang[0]))
        h1_pos = ring_ctr + 2.45 * nrm
        o_pos = h1_pos + r_oh * nrm
        v1 = _unit(pb - pa)
        o_w = m.add("O", o_pos)
        h1 = m.add("H", h1_pos, bond_to=o_w)
        th = math.radians(104.5)
        m.add("H", o_pos + r_oh * _unit(math.cos(th) * (-nrm) + math.sin(th) * v1), bond_to=o_w)
        hb_pair = (h1, a_idx)
    else:
        u = _unit(pb - pa)
        o_pos = pb + 2.85 * u
        ref = np.array([0.0, 0.0, 1.0]) if abs(u[2]) < 0.85 else np.array([1.0, 0.0, 0.0])
        v1 = _unit(np.cross(u, ref))
        o_w = m.add("O", o_pos)
        m.add("H", o_pos + r_oh * (math.cos(half) * u + math.sin(half) * v1), bond_to=o_w)
        m.add("H", o_pos + r_oh * (math.cos(half) * u - math.sin(half) * v1), bond_to=o_w)
        hb_pair = (b_idx, o_w)

    return m.build({
        "frag_a": list(range(n_a)),
        "frag_b": [n_a, n_a + 1, n_a + 2],
        "hb_pair": hb_pair,
        "water_mode": mode,
    })


def build_reference_pairs(ala_xyz: np.ndarray) -> Dict[str, Dict[str, Any]]:
    pairs: Dict[str, Dict[str, Any]] = {}

    m = MolBuilder("CH4_dimer")
    base_ala = build_amino_acid_sidechains()["ALA"]
    for s, p in zip(base_ala["symbols"], ala_xyz):
        m.add(s, p)
    for a, b in base_ala["bonds"]:
        m.bond(a, b)
    xyz2 = -ala_xyz + np.array([3.90, 0.0, 0.0])[None, :]
    for s, p in zip(base_ala["symbols"], xyz2):
        m.add(s, p)
    for a, b in base_ala["bonds"]:
        m.bond(5 + a, 5 + b)
    pairs["CH4_dimer"] = m.build({"frag_a": list(range(5)), "frag_b": list(range(5, 10)), "contact_pair": (0, 5)})

    m = MolBuilder("SaltBridge_AcO_MeNH3", charge=0)
    c_me = m.add("C", [-1.52, 0.0, 0.0])
    c_cb = m.add("C", [0.0, 0.0, 0.0], bond_to=c_me)
    o1 = m.add("O", [0.63, 1.09, 0.0], bond_to=c_cb)
    m.add("O", [0.63, -1.09, 0.0], bond_to=c_cb)
    m.add_methyl_H(c_me, c_cb, o1, base_dih=60.0)
    n_am = m.add("N", [3.35, 0.0, 0.0])
    c_am = m.add("C", [4.84, 0.0, 0.0], bond_to=n_am)
    th_t = math.radians(109.47)
    h_a1 = m.add("H", m.xyz[n_am] + 1.03 * np.array([math.cos(th_t), math.sin(th_t), 0.0]), bond_to=n_am)
    m.add("H", m.xyz[n_am] + 1.03 * np.array([math.cos(th_t), -math.sin(th_t) * 0.5, math.sin(th_t) * 0.866]), bond_to=n_am)
    m.add("H", m.xyz[n_am] + 1.03 * np.array([math.cos(th_t), -math.sin(th_t) * 0.5, -math.sin(th_t) * 0.866]), bond_to=n_am)
    m.add_methyl_H(c_am, n_am, h_a1, base_dih=60.0)
    pairs["SaltBridge"] = m.build({
        "frag_a": list(range(7)), "frag_b": list(range(7, 15)),
        "charge_a": -1, "charge_b": +1, "contact_pair": (o1, h_a1),
    })

    m = MolBuilder("Benzene_T_dimer")
    rc = 1.395
    rh = 2.480
    r1 = [m.add("C", [rc * math.cos(k * math.pi / 3.0), rc * math.sin(k * math.pi / 3.0), 0.0]) for k in range(6)]
    for k in range(6):
        m.bond(r1[k], r1[(k + 1) % 6])
    for k in range(6):
        m.add("H", [rh * math.cos(k * math.pi / 3.0), rh * math.sin(k * math.pi / 3.0), 0.0], bond_to=r1[k])
    r2 = [m.add("C", [rc * math.sin(k * math.pi / 3.0), 0.0, 5.00 - rc * math.cos(k * math.pi / 3.0)]) for k in range(6)]
    for k in range(6):
        m.bond(r2[k], r2[(k + 1) % 6])
    h2_0 = None
    for k in range(6):
        hi = m.add("H", [rh * math.sin(k * math.pi / 3.0), 0.0, 5.00 - rh * math.cos(k * math.pi / 3.0)], bond_to=r2[k])
        if k == 0:
            h2_0 = hi
    pairs["Benzene_T_dimer"] = m.build({
        "frag_a": list(range(12)), "frag_b": list(range(12, 24)), "contact_pair": (r1[0], h2_0),
    })
    return pairs
