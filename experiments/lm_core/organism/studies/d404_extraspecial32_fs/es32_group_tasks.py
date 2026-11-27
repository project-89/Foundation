"""
Wave 4 Track 4C (`d404_extraspecial32_fs`):
TRUE Frobenius-Schur Indicator Falsifier using the Order-32 Extraspecial Pair:
  - E_plus  = 2^{1+4}_+ ~= D_4 o D_4  (order 32, Z=Z_2, G/Z ~= Z_2^4, unique 4D faithful irrep FS = +1)
      * Faithfully embeds in SO(4) subset SO(5) subset SU(4)
      * ZERO faithful embedding in Sp(2) (every E_+ -> Sp(2) sends z -> +I, abelian image only)
      * ZERO non-abelian homomorphism into SU(2) (every E_+ -> SU(2) has image subset {+-I})
  - E_minus = 2^{1+4}_- ~= Q_8 o D_4  (order 32, Z=Z_2, G/Z ~= Z_2^4, unique 4D faithful irrep FS = -1)
      * Faithfully embeds in Sp(2) = U(2, H) subset SU(4)
      * ZERO faithful embedding in SO(4) or SO(5) (smallest faithful real rep has dim 8!)
      * ZERO non-abelian homomorphism into SU(2) (every E_- -> SU(2) has image subset {+-I})
  - random_32: balanced 32x32 non-Latin random table leak detector (chance = 1/32 = 0.03125).

Includes:
  - Exact Cayley table constructors from central products
  - Full programmatic algebraic & representation-theoretic verification
  - Exact balanced HiGHS MILP split solver (row/col/class balanced, 0 both-orient NC pairs)
  - Latin-square naked-singles baseline & intercalate counts
  - BinaryRewardOracle & shared exact orthonormal R^32 codebooks.
"""
from __future__ import annotations

import hashlib
import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import csc_matrix


# =============================================================================
# Exact Group Constructors: D_4, Q_8, E_+ = D_4 o D_4, E_- = Q_8 o D_4
# =============================================================================

def _make_d4_table() -> tuple[np.ndarray, int]:
    """D_4 = <a, b | a^4=1, b^2=1, b a b^-1 = a^-1>, encoded f*4 + k (f in {0,1}, k in {0..3}). Center z = 2 (a^2)."""
    T = np.zeros((8, 8), dtype=np.int64)
    for x in range(8):
        f1, k1 = x // 4, x % 4
        for y in range(8):
            f2, k2 = y // 4, y % 4
            f = f1 ^ f2
            k = ((-k1 if f2 == 1 else k1) + k2) % 4
            T[x, y] = f * 4 + k
    return T, 2


def _make_q8_table() -> tuple[np.ndarray, int]:
    """Q_8 = <i, j | i^4=1, j^2=i^2, j i j^-1 = i^-1>, encoded f*4 + k (f in {0,1}, k in {0..3}). Center z = 2 (i^2=-1)."""
    T = np.zeros((8, 8), dtype=np.int64)
    for x in range(8):
        f1, k1 = x // 4, x % 4
        for y in range(8):
            f2, k2 = y // 4, y % 4
            f = f1 ^ f2
            k = ((2 if (f1 == 1 and f2 == 1) else 0) + (-k1 if f2 == 1 else k1) + k2) % 4
            T[x, y] = f * 4 + k
    return T, 2


def _make_central_product(T1: np.ndarray, z1: int, T2: np.ndarray, z2: int) -> tuple[np.ndarray, int, list[tuple[int, int]]]:
    """
    Central product (G1 x G2) / <(z1, z2)> where z1 in Z(G1), z2 in Z(G2) are central involutions.
    Canonical indexing (N = 32):
      Each coset in G/Z ~= Z_2^4 is indexed c in 0..15, and the two elements in coset c are:
        - element c      (sign bit 0)
        - element c + 16 (sign bit 1 = z * element c)
      with identity = 0 and unique central involution z = 16!
    This guarantees IDENTICAL coset indexing across E_+ and E_-:
      central_quotient_coset_id(y) = y % 16, and z_partner(y) = y ^ 16!
    """
    n1, n2 = T1.shape[0], T2.shape[0]
    assert n1 == 8 and n2 == 8
    # Choose canonical representatives for G1/{1,z1} and G2/{1,z2}:
    # In both D4 and Q8 with encoding f*4 + k and z = 2:
    # cosets of {0, 2} are {0,2}, {1,3}, {4,6}, {5,7} -> canonical reps [0, 1, 4, 5].
    reps1 = [0, 1, 4, 5]
    reps2 = [0, 1, 4, 5]

    # Map each of 32 elements: idx = s * 16 + (i1 * 4 + i2), with s=0 -> (reps1[i1], reps2[i2]), s=1 -> (z1*reps1[i1], reps2[i2])
    elem_to_pair: list[tuple[int, int]] = []
    pair_to_elem: dict[tuple[int, int], int] = {}
    for s in range(2):
        for i1, r1 in enumerate(reps1):
            a1 = int(T1[z1, r1]) if s == 1 else r1
            for i2, r2 in enumerate(reps2):
                idx = s * 16 + i1 * 4 + i2
                elem_to_pair.append((a1, r2))
                # Both (a1, r2) and (z1*a1, z2*r2) represent the same element in the central product!
                pair_to_elem[(a1, r2)] = idx
                pair_to_elem[(int(T1[z1, a1]), int(T2[z2, r2]))] = idx

    assert len(elem_to_pair) == 32 and len(pair_to_elem) == 64
    T = np.zeros((32, 32), dtype=np.int64)
    for g in range(32):
        a1, a2 = elem_to_pair[g]
        for h in range(32):
            b1, b2 = elem_to_pair[h]
            T[g, h] = pair_to_elem[(int(T1[a1, b1]), int(T2[a2, b2]))]
    z_idx = 16
    assert int(T[z_idx, 0]) == z_idx and int(T[z_idx, z_idx]) == 0
    for y in range(32):
        assert int(T[z_idx, y]) == (y ^ 16)
    return T, z_idx, elem_to_pair


# =============================================================================
# Exact Matrix Embeddings & Representation-Theoretic Proofs
# =============================================================================

def _d4_rep_o2(x: int) -> np.ndarray:
    """Exact faithful 2x2 real orthogonal representation of D_4 in O(2)."""
    f, k = x // 4, x % 4
    # a -> [[0, -1], [1, 0]] (90 deg rot), b -> [[1, 0], [0, -1]] (reflection)
    a = np.array([[0.0, -1.0], [1.0, 0.0]], dtype=np.float64)
    b = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=np.float64)
    M = np.eye(2, dtype=np.float64)
    for _ in range(k):
        M = M @ a
    if f == 1:
        M = b @ M
    return M


def _q8_rep_su2(x: int) -> np.ndarray:
    """Exact faithful 2x2 complex unitary representation of Q_8 in SU(2)."""
    f, k = x // 4, x % 4
    im = np.array([[1j, 0.0], [0.0, -1j]], dtype=np.complex128)
    jm = np.array([[0.0, 1.0], [-1.0, 0.0]], dtype=np.complex128)
    M = np.eye(2, dtype=np.complex128)
    for _ in range(k):
        M = M @ im
    if f == 1:
        M = jm @ M
    return M


def _q8_rep_quat(x: int) -> np.ndarray:
    """Exact faithful unit-quaternion representation of Q_8 in Sp(1) = S^3."""
    f, k = x // 4, x % 4
    def qmul(p, q):
        return np.array([
            p[0]*q[0] - p[1]*q[1] - p[2]*q[2] - p[3]*q[3],
            p[0]*q[1] + p[1]*q[0] + p[2]*q[3] - p[3]*q[2],
            p[0]*q[2] - p[1]*q[3] + p[2]*q[0] + p[3]*q[1],
            p[0]*q[3] + p[1]*q[2] - p[2]*q[1] + p[3]*q[0],
        ], dtype=np.float64)
    iq = np.array([0.0, 1.0, 0.0, 0.0], dtype=np.float64)
    jq = np.array([0.0, 0.0, 1.0, 0.0], dtype=np.float64)
    q = np.array([1.0, 0.0, 0.0, 0.0], dtype=np.float64)
    for _ in range(k):
        q = qmul(q, iq)
    if f == 1:
        q = qmul(jq, q)
    return q


def _quat_left_mat4(q: np.ndarray) -> np.ndarray:
    """4x4 real matrix of left multiplication by quaternion q on H ~= R^4."""
    q0, q1, q2, q3 = q
    return np.array([
        [q0, -q1, -q2, -q3],
        [q1,  q0, -q3,  q2],
        [q2,  q3,  q0, -q1],
        [q3, -q2,  q1,  q0],
    ], dtype=np.float64)


def verify_extraspecial32_algebra(
    T: np.ndarray,
    group_name: str,
    elem_to_pair: list[tuple[int, int]],
    expected_fs: float,
    expected_order2: int,
    expected_order4: int,
) -> dict:
    """
    Complete programmatic verification of E_+ = 2^{1+4}_+ or E_- = 2^{1+4}_-:
      1. Exact Latin square, identity, associativity, unique center Z={0,16}, commutator subgroup G'=Z
      2. Exact element order distribution, conjugacy class count (17), abelianization Z_2^4
      3. Exact non-commuting pairs (480 ordered = 240 unordered) and z-anti-commuting pairs (ALL 480!)
      4. Exact intercalate count
      5. Exact faithful 4D complex irrep rho_4, exact irreducibility (1/|G| sum |chi|^2 == 1),
         exact Frobenius-Schur indicator 1/|G| sum chi(g^2) == +-1
      6. Exact Lie-group embedding proofs:
           - E_+: faithful SO(4) subset SO(5) subset SU(4); ZERO invariant skew-symmetric form -> NO faithful Sp(2)
           - E_-: faithful Sp(2) subset SU(4) (both complex 4x4 preserving Omega AND real 8x8 on H^2);
                  ZERO invariant symmetric form -> NO faithful SO(4) or SO(5) (smallest faithful real rep dim 8!)
           - BOTH: ZERO non-abelian homomorphism into SU(2) (verified via D_4 subgroup witness!)
    """
    N = T.shape[0]
    assert N == 32 and T.shape == (32, 32)
    assert np.all(T[0, :] == np.arange(N)) and np.all(T[:, 0] == np.arange(N))
    for i in range(N):
        assert set(T[i, :].tolist()) == set(range(N))
        assert set(T[:, i].tolist()) == set(range(N))
    for a in range(N):
        for b in range(N):
            ab = T[a, b]
            for c in range(N):
                assert T[ab, c] == T[a, T[b, c]]

    inv = np.array([int(np.where(T[g] == 0)[0][0]) for g in range(N)], dtype=np.int64)
    center = [z for z in range(N) if np.all(T[z, :] == T[:, z])]
    assert center == [0, 16], f"Expected center [0, 16], got {center}"
    z_idx = 16
    assert T[z_idx, z_idx] == 0

    comms = sorted({int(T[T[a, b], inv[T[b, a]]]) for a in range(N) for b in range(N)})
    assert comms == [0, 16], f"Expected G' = Z = [0, 16], got {comms}"

    # Conjugacy classes
    conj_classes = []
    seen = set()
    for g in range(N):
        if g not in seen:
            cls = sorted({int(T[T[x, g], inv[x]]) for x in range(N)})
            conj_classes.append(cls)
            seen.update(cls)
    assert len(conj_classes) == 17, f"Expected 17 conjugacy classes, got {len(conj_classes)}"

    # Element orders
    orders = {}
    for g in range(N):
        cur, k = g, 1
        while cur != 0:
            cur = int(T[cur, g])
            k += 1
        orders[k] = orders.get(k, 0) + 1
    assert orders == {1: 1, 2: expected_order2, 4: expected_order4}, f"Unexpected orders: {orders}"

    # Abelianization G/G' ~= Z_2^4: verify every quotient element squares to identity and commutes
    cosets = np.arange(N) % 16
    for a in range(N):
        assert cosets[int(T[a, a])] == 0, "G/Z must have exponent 2!"
        for b in range(N):
            assert cosets[int(T[a, b])] == cosets[int(T[b, a])], "G/Z must be abelian!"

    # Non-commuting & z-anti-commuting pairs
    nc_ord = int(np.sum(T != T.T))
    z_anti_ord = int(np.sum((T != T.T) & (T == T[z_idx, T.T])))
    assert nc_ord == 480 and z_anti_ord == 480, f"Expected 480/480, got {nc_ord}/{z_anti_ord}"

    # Exact intercalates (2x2 Latin subsquares)
    intercalates = 0
    for r1 in range(N):
        for r2 in range(r1 + 1, N):
            for c1 in range(N):
                for c2 in range(c1 + 1, N):
                    if T[r1, c1] == T[r2, c2] and T[r1, c2] == T[r2, c1]:
                        intercalates += 1
    # Formula for finite groups: #intercalates = (#elements of order 2) * (N/2)^2?
    # Wait: check whether intercalates == expected_order2 * (N//2)**2 holds in general!
    # Actually an intercalate (r1,r2;c1,c2) satisfies r1 c1 = r2 c2 and r1 c2 = r2 c1
    # <=> (r2^-1 r1) c1 = c2 and (r2^-1 r1) c2 = c1 <=> (r2^-1 r1)^2 = 1 and r2^-1 r1 != 1!
    # For each of I involutions t, and each unordered pair {r1, r2=r1*t} (N/2 pairs) and {c1, c2=t*c1} (N/2 pairs):
    # Wait: if r2 = r1 t, then r1 c1 = r1 t c2 => c1 = t c2, and r1 c2 = r1 t c1 => c2 = t c1!
    # Wait: that requires r2 = r1 t (right) AND c2 = t c1 (left), so t is a single involution, giving I * (N/2) * (N/2)!
    assert intercalates == expected_order2 * (N // 2) ** 2, f"Intercalate formula mismatch: {intercalates}"

    # Construct explicit faithful 4D complex representation rho_4
    rho4 = np.zeros((N, 4, 4), dtype=np.complex128)
    for g, (a1, a2) in enumerate(elem_to_pair):
        if group_name == "E_plus":
            rho4[g] = np.kron(_d4_rep_o2(a1), _d4_rep_o2(a2))
        elif group_name == "E_minus":
            rho4[g] = np.kron(_q8_rep_su2(a1), _d4_rep_o2(a2))
        else:
            raise ValueError(group_name)

    # Verify exact unitary homomorphism & faithfulness & SU(4)
    for g in range(N):
        M = rho4[g]
        assert np.allclose(M.conj().T @ M, np.eye(4), atol=1e-12)
        assert abs(np.linalg.det(M) - 1.0) < 1e-12, f"det(rho4[{g}]) != +1"
        for h in range(N):
            assert np.allclose(rho4[g] @ rho4[h], rho4[int(T[g, h])], atol=1e-12)
    for g in range(N):
        for h in range(g + 1, N):
            assert np.linalg.norm(rho4[g] - rho4[h]) > 1e-6
    assert np.allclose(rho4[z_idx], -np.eye(4), atol=1e-12)

    # Exact character, irreducibility, and Frobenius-Schur indicator
    chi = np.array([np.trace(rho4[g]) for g in range(N)], dtype=np.complex128)
    irred_norm = float(np.mean(np.abs(chi) ** 2))
    assert abs(irred_norm - 1.0) < 1e-12
    fs_val = float(np.real(np.mean([chi[int(T[g, g])] for g in range(N)])))
    assert abs(fs_val - expected_fs) < 1e-12, f"Expected FS={expected_fs}, got {fs_val}"

    # Verify unique invariant bilinear form on C^4 via Reynolds projector:
    # Solve M^T B M = B for all g in G -> nullspace of (M^T kron M^T - I_16)
    A_bilin = np.vstack([np.kron(rho4[g].T, rho4[g].T) - np.eye(16) for g in range(N)])
    _, svals, Vh = np.linalg.svd(A_bilin)
    null_dim = int(np.sum(svals < 1e-10))
    assert null_dim == 1, f"Expected 1D invariant bilinear form space, got {null_dim}"
    B_inv = Vh[-1].reshape(4, 4)
    B_inv = B_inv / np.linalg.norm(B_inv)
    is_sym = bool(np.allclose(B_inv, B_inv.T, atol=1e-10))
    is_skew = bool(np.allclose(B_inv, -B_inv.T, atol=1e-10))

    if group_name == "E_plus":
        assert is_sym and not is_skew
        # Faithful SO(4) & SO(5) check: rho4 is purely real orthogonal det=+1
        assert np.max(np.abs(rho4.imag)) < 1e-12
        rho_so4 = rho4.real
        rho_so5 = np.zeros((N, 5, 5), dtype=np.float64)
        for g in range(N):
            rho_so5[g, :4, :4] = rho_so4[g]
            rho_so5[g, 4, 4] = 1.0
            assert np.allclose(rho_so5[g].T @ rho_so5[g], np.eye(5), atol=1e-12)
            assert abs(np.linalg.det(rho_so5[g]) - 1.0) < 1e-12
        embeds = {"SO4": True, "SO5": True, "Sp2": False, "SU4": True, "SU2": False, "U1": False}
    else:
        assert is_skew and not is_sym
        # Faithful Sp(2) check: preserves canonical skew-symmetric Omega = J_2 kron I_2
        J2 = np.array([[0.0, 1.0], [-1.0, 0.0]], dtype=np.complex128)
        Omega = np.kron(J2, np.eye(2, dtype=np.complex128))
        for g in range(N):
            assert np.allclose(rho4[g].T @ Omega @ rho4[g], Omega, atol=1e-12)
        # Also verify explicit 8x8 real representation of Sp(2) = U(2, H) acting on H^2 ~= R^8!
        rho_sp2_r8 = np.zeros((N, 8, 8), dtype=np.float64)
        for g, (a1, a2) in enumerate(elem_to_pair):
            qL = _quat_left_mat4(_q8_rep_quat(a1))  # 4x4 real
            R2 = _d4_rep_o2(a2)                     # 2x2 real orthogonal
            # Action on H^2 (two R^4 blocks): (R2 kron qL) is 8x8 real orthogonal in Sp(2) subset SO(8)
            M8 = np.kron(R2, qL)
            assert np.allclose(M8.T @ M8, np.eye(8), atol=1e-12)
            assert abs(np.linalg.det(M8) - 1.0) < 1e-12
            rho_sp2_r8[g] = M8
        for g in range(N):
            for h in range(N):
                assert np.allclose(rho_sp2_r8[g] @ rho_sp2_r8[h], rho_sp2_r8[int(T[g, h])], atol=1e-12)
        embeds = {"SO4": False, "SO5": False, "Sp2": True, "SU4": True, "SU2": False, "U1": False}

    # Verify D_4 subgroup containing z=16 exists in BOTH E_+ and E_- (proving ZERO non-abelian SU(2) image!)
    # Second factor (1, d) for d in D_4 has (1, a) and (1, b):
    idx_1_a = [g for g, p in enumerate(elem_to_pair) if p == (0, 1)][0]
    idx_1_b = [g for g, p in enumerate(elem_to_pair) if p == (0, 4)][0]
    # Check a^2 == z, b^2 == 1, b a b^-1 == a^-1 = z*a
    assert int(T[idx_1_a, idx_1_a]) == z_idx
    assert int(T[idx_1_b, idx_1_b]) == 0
    assert int(T[T[idx_1_b, idx_1_a], idx_1_b]) == int(T[z_idx, idx_1_a])

    return {
        "group": group_name,
        "order": N,
        "center": center,
        "z_idx": z_idx,
        "commutator_subgroup": comms,
        "n_conjugacy_classes": len(conj_classes),
        "irrep_degrees": "1^16, 4^1",
        "quotient": "Z_2^4 (abelian, order 16)",
        "element_orders": orders,
        "n_order2": expected_order2,
        "n_order4": expected_order4,
        "nc_ord": nc_ord,
        "nc_unord": nc_ord // 2,
        "z_anti_ord": z_anti_ord,
        "z_anti_unord": z_anti_ord // 2,
        "intercalates": intercalates,
        "frobenius_schur_indicator": round(fs_val, 6),
        "invariant_bilinear_form_type": "symmetric" if is_sym else "skew-symmetric",
        "faithful_embeddings": embeds,
        "d4_witness_generators": {"a_idx": idx_1_a, "b_idx": idx_1_b, "a2_eq_z": True, "b2_eq_1": True},
    }


def make_e_plus_table() -> tuple[np.ndarray, dict]:
    Td4, zd4 = _make_d4_table()
    T, _, e2p = _make_central_product(Td4, zd4, Td4, zd4)
    meta = verify_extraspecial32_algebra(T, "E_plus", e2p, expected_fs=+1.0, expected_order2=19, expected_order4=12)
    return T, meta


def make_e_minus_table() -> tuple[np.ndarray, dict]:
    Tq8, zq8 = _make_q8_table()
    Td4, zd4 = _make_d4_table()
    T, _, e2p = _make_central_product(Tq8, zq8, Td4, zd4)
    meta = verify_extraspecial32_algebra(T, "E_minus", e2p, expected_fs=-1.0, expected_order2=11, expected_order4=20)
    return T, meta


def make_random32_table(seed: int, split_idx: int = 0) -> np.ndarray:
    """Balanced 32x32 non-Latin random table (exact 32 occurrences of each class 0..31) -- leak detector."""
    rng = np.random.default_rng([20261126, 77732, int(seed), int(split_idx)])
    vals = np.repeat(np.arange(32, dtype=np.int64), 32)
    rng.shuffle(vals)
    return vals.reshape(32, 32)


def group_z_idx(group_name: str) -> int | None:
    if group_name in ("E_plus", "E_minus"):
        return 16
    return None


def central_quotient_coset_id(group_name: str, y: np.ndarray) -> np.ndarray | None:
    """Exact central-quotient coset G / Z(G) ~= Z_2^4 (16 cosets): y % 16 in 0..15, fiber {y, y^16}."""
    if group_name in ("E_plus", "E_minus"):
        return np.asarray(y, dtype=np.int64) % 16
    return None


def verify_quotient_homomorphism(group_name: str, T: np.ndarray) -> None:
    z = group_z_idx(group_name)
    assert z == 16
    N = T.shape[0]
    c = central_quotient_coset_id(group_name, np.arange(N))
    assert len(set(c.tolist())) == 16
    for y in range(N):
        assert c[y] == c[int(T[z, y])]
    qmap = {}
    for a in range(N):
        for b in range(N):
            key = (int(c[a]), int(c[b]))
            val = int(c[int(T[a, b])])
            if key in qmap:
                assert qmap[key] == val
            else:
                qmap[key] = val


def encode_mask_hex(mask: np.ndarray) -> str:
    flat = np.asarray(mask, dtype=bool).reshape(-1)
    val = 0
    for i, bit in enumerate(flat):
        if bit:
            val |= (1 << i)
    width = (len(flat) + 3) // 4
    return f"{val:0{width}x}"


def decode_mask_hex(hex_str: str, n: int = 32) -> np.ndarray:
    val = int(hex_str, 16)
    flat = np.array([(val >> i) & 1 for i in range(n * n)], dtype=bool)
    return flat.reshape(n, n)


# =============================================================================
# Exact HiGHS MILP Balanced Split Solver for Order 32 (N=32, 1024 cells)
# =============================================================================

def _solve_balanced_split_milp(
    table: np.ndarray,
    rng: np.random.Generator,
    k_per_row: int,
    exact_rev_nc: int | None,
    z_idx: int | None = 16,
    exact_cxc: int | None = None,
    used_masks: list[np.ndarray] | None = None,
) -> np.ndarray:
    """
    Construct an EXACT balanced 32 x 32 boolean mask `held` via HiGHS MILP:
      - Every row g1 has exactly `k_per_row` held-out entries
      - Every col g2 has exactly `k_per_row` held-out entries
      - Every output class y in 0..31 has exactly `k_per_row` held-out entries
      - NEVER holds out both (g, h) and (h, g) for any non-commuting pair
      - Exact `rev_nc` (= exact `z_anti` since ALL 240 NC pairs are z-anti!) and `cxc` counts when specified.
    """
    N = table.shape[0]
    nv = N * N
    total_held = N * k_per_row
    noncomm = (table != table.T)
    center = {0, z_idx} if z_idx is not None else set()

    rows: list[int] = []
    cols: list[int] = []
    data: list[float] = []
    lb: list[float] = []
    ub: list[float] = []
    r_idx = 0

    def add_con(idxs: list[int], lo: float, hi: float) -> None:
        nonlocal r_idx
        for i in idxs:
            rows.append(r_idx)
            cols.append(i)
            data.append(1.0)
        lb.append(float(lo))
        ub.append(float(hi))
        r_idx += 1

    for r in range(N):
        add_con([r * N + c for c in range(N)], k_per_row, k_per_row)
    for c in range(N):
        add_con([r * N + c for r in range(N)], k_per_row, k_per_row)
    for y in range(N):
        add_con([r * N + c for r in range(N) for c in range(N) if int(table[r, c]) == y], k_per_row, k_per_row)

    if exact_rev_nc is not None:
        nc_cells = []
        for a in range(N):
            for b in range(a + 1, N):
                if noncomm[a, b]:
                    add_con([a * N + b, b * N + a], 0, 1)
                    nc_cells.extend([a * N + b, b * N + a])
        add_con(nc_cells, exact_rev_nc, exact_rev_nc)

    if exact_cxc is not None and z_idx is not None:
        cxc_cells = [r * N + c for r in (0, z_idx) for c in (0, z_idx)]
        add_con(cxc_cells, exact_cxc, exact_cxc)

    if used_masks:
        for prev in used_masks:
            prev_idxs = [int(i) for i in np.flatnonzero(prev.reshape(nv))]
            add_con(prev_idxs, 0, total_held - 1)

    A = csc_matrix((data, (rows, cols)), shape=(r_idx, nv))
    c_obj = rng.standard_normal(nv)
    res = milp(
        c=c_obj,
        integrality=np.ones(nv, dtype=np.int64),
        bounds=Bounds(0.0, 1.0),
        constraints=LinearConstraint(A, lb, ub),
        options={"mip_rel_gap": 0.80, "time_limit": 5.0},
    )
    if not res.success:
        raise RuntimeError(
            f"MILP failed to find balanced split: N={N}, k={k_per_row}, nc={exact_rev_nc}, cxc={exact_cxc} ({res.message})"
        )
    held = np.round(res.x).astype(bool).reshape(N, N)

    # Strict mathematical invariant assertions
    assert int(np.sum(held)) == total_held
    assert np.all(np.sum(held, axis=1) == k_per_row)
    assert np.all(np.sum(held, axis=0) == k_per_row)
    for y in range(N):
        assert int(np.sum(held & (table == y))) == k_per_row
    if exact_rev_nc is not None:
        assert not np.any(held & held.T & noncomm)
        assert int(np.sum(held & noncomm)) == exact_rev_nc
    if exact_cxc is not None:
        got_cxc = sum(1 for r in center for c in center if held[r, c])
        assert got_cxc == exact_cxc
    return held


def _pack_split(table: np.ndarray, group_name: str, mask: np.ndarray, split_idx: int, split_type: str) -> dict:
    N = table.shape[0]
    z = group_z_idx(group_name)
    noncomm = (table != table.T)
    z_anti_mask = (noncomm & (table == table[z, table.T])) if z is not None else np.zeros((N, N), dtype=bool)
    center = {0, z} if z is not None else set()

    tr = np.argwhere(~mask).astype(np.int64)
    ho = np.argwhere(mask).astype(np.int64)
    rev_nc = np.array([bool(noncomm[r, c] and (not mask[c, r])) for r, c in ho], dtype=bool)
    rev_za = np.array([bool(z_anti_mask[r, c] and (not mask[c, r])) for r, c in ho], dtype=bool)
    cxc = int(sum(1 for r, c in ho if (int(r) in center and int(c) in center)))
    return {
        "split_idx": int(split_idx),
        "split_type": str(split_type),
        "group_order": int(N),
        "mask": mask,
        "mask_hex": encode_mask_hex(mask),
        "train_pairs": tr,
        "heldout_pairs": ho,
        "heldout_is_rev_noncomm": rev_nc,
        "heldout_is_rev_z_anti": rev_za,
        "n_rev_noncomm": int(np.sum(rev_nc)),
        "n_rev_z_anti": int(np.sum(rev_za)),
        "center_x_center_held": cxc,
    }


def make_order32_splits(
    table: np.ndarray,
    group_name: str,
    seed: int,
    n_witnessed: int = 1,
    n_one_orient: int = 1,
) -> list[dict]:
    """
    Order 32 (E_plus, E_minus) strictly balanced splits (row=col=class=k; ALL 240 unordered NC pairs are z-anti!):
      - `witnessed`: k=12 (384 held-out = 37.5%, 640 train = 62.5%),
                     exact 160/240 unordered z-anti NC pairs held out in 1 orientation
                     (80 z-anti pairs witnessed in BOTH orientations in train!),
                     exact 2/4 center x center held out, latin_forced < 0.01.
      - `1-orient`:  k=14 (448 held-out = 43.75%, 576 train = 56.25%),
                     exact 240/240 ALL unordered z-anti NC pairs held out in 1 orientation
                     (0 two-orientation NC witnesses!),
                     exact 2/4 center x center held out, latin_forced = 0.0000.
    """
    assert group_name in ("E_plus", "E_minus")
    g_tag = sum(ord(c) for c in group_name)
    rng = np.random.default_rng([20261126, 42432, g_tag, int(seed)])
    used: list[np.ndarray] = []
    splits = []
    idx = 0
    for _ in range(n_witnessed):
        m = _solve_balanced_split_milp(
            table, rng, k_per_row=12, exact_rev_nc=160, z_idx=16, exact_cxc=2, used_masks=used,
        )
        used.append(m)
        splits.append(_pack_split(table, group_name, m, idx, "witnessed"))
        idx += 1
    for _ in range(n_one_orient):
        m = _solve_balanced_split_milp(
            table, rng, k_per_row=14, exact_rev_nc=240, z_idx=16, exact_cxc=2, used_masks=used,
        )
        used.append(m)
        splits.append(_pack_split(table, group_name, m, idx, "1-orient"))
        idx += 1
    return splits


def make_random32_splits(seed: int, n_splits: int = 1) -> list[tuple[np.ndarray, dict]]:
    """Balanced random 32x32 table leak-detector splits matching witnessed k=12 (384 held-out / 640 train)."""
    out = []
    for idx in range(n_splits):
        tab = make_random32_table(seed, split_idx=idx)
        rng = np.random.default_rng([20261126, 62432, int(seed), int(idx)])
        m = _solve_balanced_split_milp(tab, rng, k_per_row=12, exact_rev_nc=None, z_idx=None, exact_cxc=None, used_masks=None)
        out.append((tab, _pack_split(tab, "random_32", m, idx, "random_32")))
    return out


def latin_square_baseline(table: np.ndarray, mask: np.ndarray) -> dict:
    """Deterministic iterative Latin-square constraint propagation (naked singles) on held-out mask."""
    N = table.shape[0]
    known = np.where(mask, -1, table).copy()
    cands = {}
    for r in range(N):
        for c in range(N):
            if known[r, c] == -1:
                used = set(known[r, known[r, :] >= 0].tolist()) | set(known[known[:, c] >= 0, c].tolist())
                cands[(r, c)] = set(range(N)) - used

    changed = True
    while changed:
        changed = False
        for (r, c) in list(cands.keys()):
            if len(cands[(r, c)]) == 1:
                val = next(iter(cands.pop((r, c))))
                known[r, c] = val
                changed = True
                for (r2, c2), s2 in cands.items():
                    if r2 == r or c2 == c:
                        s2.discard(val)

    ho = np.argwhere(mask)
    forced_correct = 0
    uniform_exp = 0.0
    for r, c in ho:
        ri, ci = int(r), int(c)
        if known[ri, ci] != -1:
            if known[ri, ci] == table[ri, ci]:
                forced_correct += 1
                uniform_exp += 1.0
        else:
            s = cands[(ri, ci)]
            if int(table[ri, ci]) in s:
                uniform_exp += 1.0 / float(len(s))
    n_ho = len(ho)
    return {
        "n_heldout": int(n_ho),
        "latin_forced_acc": forced_correct / float(n_ho),
        "latin_uniform_cand_acc": uniform_exp / float(n_ho),
    }


class BinaryRewardOracle:
    """Strict binary reward oracle: oscillator system NEVER sees ground-truth table[g1, g2]."""

    def __init__(self, table: np.ndarray):
        self._table = np.asarray(table, dtype=np.int64).copy()
        self.n_queries = 0

    def query_batch(self, g1_idx, g2_idx, chosen) -> np.ndarray:
        g1 = np.asarray(g1_idx, dtype=np.int64)
        g2 = np.asarray(g2_idx, dtype=np.int64)
        ch = np.asarray(chosen, dtype=np.int64)
        self.n_queries += len(ch)
        return (ch == self._table[g1, g2]).astype(np.int64)

    def evaluate_accuracy(self, g1_idx, g2_idx, preds) -> tuple[float, int, int]:
        targets = self._table[np.asarray(g1_idx, dtype=np.int64), np.asarray(g2_idx, dtype=np.int64)]
        c = int(np.sum(np.asarray(preds, dtype=np.int64) == targets))
        n = int(len(targets))
        return (c / n if n > 0 else 0.0), c, n


def make_shared_codebook(seed: int, n_classes: int = 32, real_dim: int = 32, unit_norm_scale: float = 0.8) -> np.ndarray:
    """Generate `n_classes` exact mutually orthogonal codewords in R^32, shared bit-for-bit across all arms."""
    assert real_dim >= n_classes and real_dim % 4 == 0
    rng = np.random.default_rng([20261126, 27185, int(n_classes), int(seed)])
    A = rng.standard_normal((real_dim, n_classes))
    Q, _ = np.linalg.qr(A)
    scale = np.sqrt(real_dim / 4.0) * float(unit_norm_scale)
    codes = (Q.T * scale).astype(np.float64)
    G = codes @ codes.T
    expected = (scale ** 2) * np.eye(n_classes)
    assert np.max(np.abs(G - expected)) < 1e-11
    return np.ascontiguousarray(codes)


def file_sha256(path: str) -> str:
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


if __name__ == "__main__":
    import json
    import time
    t0 = time.time()
    Tp, mp_meta = make_e_plus_table()
    Tm, mm_meta = make_e_minus_table()
    verify_quotient_homomorphism("E_plus", Tp)
    verify_quotient_homomorphism("E_minus", Tm)
    print("=== E_plus (2^{1+4}_+ ~= D_4 o D_4) VERIFIED ===")
    print(json.dumps(mp_meta, indent=2))
    print("\n=== E_minus (2^{1+4}_- ~= Q_8 o D_4) VERIFIED ===")
    print(json.dumps(mm_meta, indent=2))
    # Test MILP splits speed & invariants
    for gname, tab in [("E_plus", Tp), ("E_minus", Tm)]:
        ts = time.time()
        sps = make_order32_splits(tab, gname, seed=101, n_witnessed=1, n_one_orient=1)
        for sp in sps:
            lb = latin_square_baseline(tab, sp["mask"])
            print(
                f"{gname:7s} {sp['split_type']:9s}: tr={len(sp['train_pairs'])} ho={len(sp['heldout_pairs'])} "
                f"rev_nc={sp['n_rev_noncomm']} rev_za={sp['n_rev_z_anti']} cxc={sp['center_x_center_held']} "
                f"latin_forced={lb['latin_forced_acc']:.4f} latin_unif={lb['latin_uniform_cand_acc']:.4f}"
            )
        print(f"  split solve time: {time.time()-ts:.2f}s")
    ts = time.time()
    rtab, rsp = make_random32_splits(101, n_splits=1)[0]
    print(f"random_32: tr={len(rsp['train_pairs'])} ho={len(rsp['heldout_pairs'])} ({time.time()-ts:.2f}s)")
    print(f"Total algebraic & split verification elapsed: {time.time()-t0:.2f}s")
