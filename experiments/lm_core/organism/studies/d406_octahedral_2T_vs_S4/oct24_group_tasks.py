"""
Wave 4 Track 4F (`d406_octahedral_2T_vs_S4`):
Matched-Order-24 3-Diamond Double-Group Universal-Cover Falsifier:
  - `2T` ~= SL(2, 3) (Binary Tetrahedral spinor group, order 24):
      * 24 Hurwitz unit quaternions in S^3 = SU(2); unique central involution z = -1 (index 12)
      * Quotient 2T / {+1, -1} ~= A_4 (order 12, rotational symmetries of the tetrahedron)
      * Element orders: {1: 1, 2: 1, 3: 8, 4: 6, 6: 8}; 7 conjugacy classes; irrep degrees 1^3, 2^3, 3^1
      * Faithfully embeds in SU(2) and SO(4)
      * ZERO faithful embedding in SO(3): every 2T -> SO(3) kills z -> +I, collapsing 2T to A_4 subset SO(3)
        (Center Symmetry Obstruction, LT-116!)
      * ZERO non-abelian embedding in U(1)
  - `S_4` ~= O (Octahedral / 3-diamond bosonic rotational symmetry group, order 24):
      * 24 permutations of Fin 4 = rotational symmetries of the cube/octahedron O subset SO(3)
      * Trivial center Z(S_4) = {e}; normal chain {e} < V_4 < A_4 < S_4
      * Element orders: {1: 1, 2: 9, 3: 8, 4: 6}; 5 conjugacy classes; irrep degrees 1^2, 2^1, 3^2
      * Faithfully embeds in SO(3) and SO(4)
      * ZERO non-abelian homomorphism into SU(2): every S_4 -> SU(2) kills A_4 (including V_4) and
        factors through the abelian sign character S_4 -> {+I, -I}
      * ZERO non-abelian embedding in U(1)
  - `random_24`: balanced 24x24 non-Latin random table leak detector (chance = 1/24 = 0.04167).

Includes:
  - Exact Cayley table constructors for 2T (Hurwitz quaternions) and S_4 (Fin 4 permutations)
  - Full programmatic algebraic & representation-theoretic verification
  - Exact balanced HiGHS MILP split solver (row/col/class balanced, 0 both-orient NC pairs)
  - Latin-square naked-singles baseline & exact intercalate counts
  - Shared exact orthonormal R^24 mouth codebooks (zero unused dead code).
"""
from __future__ import annotations

import hashlib
import itertools
import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import csc_matrix


# =============================================================================
# Exact Group Constructors: 2T (Binary Tetrahedral) and S_4 (Octahedral O)
# =============================================================================

def _qmul(p: np.ndarray, q: np.ndarray) -> np.ndarray:
    """Hamilton quaternion multiplication (w, x, y, z)."""
    return np.array([
        p[0] * q[0] - p[1] * q[1] - p[2] * q[2] - p[3] * q[3],
        p[0] * q[1] + p[1] * q[0] + p[2] * q[3] - p[3] * q[2],
        p[0] * q[2] - p[1] * q[3] + p[2] * q[0] + p[3] * q[1],
        p[0] * q[3] + p[1] * q[2] - p[2] * q[1] + p[3] * q[0],
    ], dtype=np.float64)


def _quat_to_so3(q: np.ndarray) -> np.ndarray:
    """Exact double-cover homomorphism pi: SU(2) = S^3 -> SO(3) (ker = {+1, -1})."""
    w, x, y, z = q
    return np.array([
        [1.0 - 2.0 * (y * y + z * z), 2.0 * (x * y - w * z),       2.0 * (x * z + w * y)],
        [2.0 * (x * y + w * z),       1.0 - 2.0 * (x * x + z * z), 2.0 * (y * z - w * x)],
        [2.0 * (x * z - w * y),       2.0 * (y * z + w * x),       1.0 - 2.0 * (x * x + y * y)],
    ], dtype=np.float64)


def _quat_left_mat4(q: np.ndarray) -> np.ndarray:
    """Exact faithful embedding SU(2) = S^3 -> SO(4) via left quaternion multiplication."""
    q0, q1, q2, q3 = q
    return np.array([
        [q0, -q1, -q2, -q3],
        [q1,  q0, -q3,  q2],
        [q2,  q3,  q0, -q1],
        [q3, -q2,  q1,  q0],
    ], dtype=np.float64)


def _hurwitz_2t_elements() -> np.ndarray:
    """
    Canonical ordering of the 24 Hurwitz unit quaternions forming 2T subset S^3 = SU(2):
      - Indices 0..11:  canonical coset representatives +r_c (first non-zero coordinate > 0), with r_0 = +1
      - Indices 12..23: negatives -r_c, with index 12 = -1 = z (the unique central involution!)
    Guarantees:
      - identity = 0, unique central involution z = 12
      - z * y = (y + 12) % 24 for ALL y in 0..23
      - central_quotient_coset_id("2T", y) = y % 12 in 0..11 (exact 12 cosets of 2T / {+1,-1} ~= A_4).
    """
    reps = [
        np.array([1.0, 0.0, 0.0, 0.0]),
        np.array([0.0, 1.0, 0.0, 0.0]),
        np.array([0.0, 0.0, 1.0, 0.0]),
        np.array([0.0, 0.0, 0.0, 1.0]),
    ]
    for s1, s2, s3 in itertools.product((1.0, -1.0), repeat=3):
        reps.append(0.5 * np.array([1.0, s1, s2, s3], dtype=np.float64))
    assert len(reps) == 12
    elems = reps + [-r for r in reps]
    arr = np.asarray(elems, dtype=np.float64)
    assert arr.shape == (24, 4)
    return arr


def _make_2t_raw() -> tuple[np.ndarray, np.ndarray]:
    quats = _hurwitz_2t_elements()
    keys = [tuple(int(round(2.0 * x)) for x in q) for q in quats]
    key_to_idx = {k: i for i, k in enumerate(keys)}
    assert len(key_to_idx) == 24
    T = np.zeros((24, 24), dtype=np.int64)
    for g in range(24):
        for h in range(24):
            prod = _qmul(quats[g], quats[h])
            k = tuple(int(round(2.0 * x)) for x in prod)
            T[g, h] = key_to_idx[k]
    return T, quats


def _make_s4_raw() -> tuple[np.ndarray, list[tuple[int, ...]], np.ndarray]:
    """
    Canonical construction of S_4 = Sym({0, 1, 2, 3}) ~= O subset SO(3) (order 24):
      - Permutations in lexicographic order so index 0 = (0, 1, 2, 3) = identity
      - Composition: (p * q)(x) = p[q[x]]
      - Exact faithful 3x3 octahedral representation in SO(3) via action on the 4 body diagonals
        v_0=(1,1,1), v_1=(1,-1,-1), v_2=(-1,1,-1), v_3=(-1,-1,1) of the cube:
        Every permutation sigma in S_4 corresponds to a UNIQUE matrix R(sigma) in SO(3)
        permuting the 4 unsigned lines {+-v_0, +-v_1, +-v_2, +-v_3} (with sign chosen so det(R)=+1)!
    """
    perms = list(itertools.permutations(range(4)))
    assert len(perms) == 24 and perms[0] == (0, 1, 2, 3)
    p2i = {p: i for i, p in enumerate(perms)}
    T = np.zeros((24, 24), dtype=np.int64)
    for g, p in enumerate(perms):
        for h, q in enumerate(perms):
            comp = tuple(p[q[x]] for x in range(4))
            T[g, h] = p2i[comp]

    # Exact faithful octahedral embedding S_4 -> O subset SO(3):
    # The 4 cube body diagonals v_0..v_3 satisfy v_0 + v_1 + v_2 + v_3 = 0.
    # For any permutation p in S_4, let sgn(p) in {+1, -1} be its parity.
    # The linear map sending v_i -> sgn(p) * v_{p(i)} is an EXACT orthogonal matrix with det = +1!
    # Proof:
    #   Since v_i . v_j = 3 if i==j else -1, permuting v_i -> v_{p(i)} is an isometry in O(3)
    #   with determinant equal to sgn(p) (every transposition swaps two diagonals = reflection, det=-1).
    #   Multiplying by sgn(p) * I_3 multiplies det by sgn(p)^3 = sgn(p), giving det = sgn(p)^2 = +1!
    #   And since sgn(p * q) = sgn(p) * sgn(q), R(p * q) = R(p) @ R(q) is an EXACT homomorphism into SO(3)!
    V = np.array([
        [ 1.0,  1.0,  1.0],
        [ 1.0, -1.0, -1.0],
        [-1.0,  1.0, -1.0],
        [-1.0, -1.0,  1.0],
    ], dtype=np.float64)  # (4, 3); V.T @ V = 4 * I_3
    assert np.allclose(V.T @ V, 4.0 * np.eye(3), atol=1e-12)

    def perm_sign(p: tuple[int, ...]) -> float:
        inv_cnt = sum(1 for i in range(4) for j in range(i + 1, 4) if p[i] > p[j])
        return -1.0 if (inv_cnt % 2 == 1) else 1.0

    rho_so3 = np.zeros((24, 3, 3), dtype=np.float64)
    for g, p in enumerate(perms):
        sg = perm_sign(p)
        Vp = sg * np.array([V[p[i]] for i in range(4)], dtype=np.float64)
        # Solve R @ V[i] = Vp[i] => R @ V.T = Vp.T => R = (1/4) * Vp.T @ V
        R = 0.25 * (Vp.T @ V)
        assert np.allclose(R @ V.T, Vp.T, atol=1e-12)
        assert np.allclose(R.T @ R, np.eye(3), atol=1e-12)
        assert abs(np.linalg.det(R) - 1.0) < 1e-12
        rho_so3[g] = R

    return T, perms, rho_so3


# =============================================================================
# Programmatic Algebraic & Representation-Theoretic Verification
# =============================================================================

def _verify_common_group_axioms(T: np.ndarray) -> tuple[np.ndarray, list[int], list[int], list[list[int]], dict[int, int], int, int]:
    N = T.shape[0]
    assert N == 24 and T.shape == (24, 24)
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
    # Commutator subgroup G' = <[a, b]>
    gens = {int(T[T[a, b], inv[T[b, a]]]) for a in range(N) for b in range(N)}
    comm_sub = set(gens)
    changed = True
    while changed:
        changed = False
        for x in list(comm_sub):
            for y in list(comm_sub):
                xy = int(T[x, y])
                if xy not in comm_sub:
                    comm_sub.add(xy)
                    changed = True
    comms = sorted(comm_sub)

    conj_classes = []
    seen = set()
    for g in range(N):
        if g not in seen:
            cls = sorted({int(T[T[x, g], inv[x]]) for x in range(N)})
            conj_classes.append(cls)
            seen.update(cls)

    orders: dict[int, int] = {}
    for g in range(N):
        cur, k = g, 1
        while cur != 0:
            cur = int(T[cur, g])
            k += 1
        orders[k] = orders.get(k, 0) + 1

    nc_ord = int(np.sum(T != T.T))

    # Exhaustive exact intercalate count (2x2 Latin subsquares)
    intercalates = 0
    for r1 in range(N):
        for r2 in range(r1 + 1, N):
            for c1 in range(N):
                for c2 in range(c1 + 1, N):
                    if T[r1, c1] == T[r2, c2] and T[r1, c2] == T[r2, c1]:
                        intercalates += 1
    assert intercalates == orders.get(2, 0) * (N // 2) ** 2, f"Intercalate mismatch: {intercalates}"
    return inv, center, comms, conj_classes, orders, nc_ord, intercalates


def verify_2t_algebra(T: np.ndarray, quats: np.ndarray) -> dict:
    """
    Complete programmatic verification of 2T ~= SL(2, 3) (order 24):
      1. Group axioms, center Z = {0, 12}, commutator subgroup G' = Q_8 (order 8), G'' = Z = {0, 12}
      2. Element orders {1: 1, 2: 1, 3: 8, 4: 6, 6: 8}, 7 conjugacy classes, 144 intercalates
      3. Faithful embedding 2T -> SU(2) (via unit quaternions) & 2T -> SO(4) (left multiplication)
      4. Quotient homomorphism 2T -> A_4 subset SO(3) sending z = 12 -> +I_3 (exact 2-to-1 cover!)
      5. Obstruction proof (no faithful 2T -> SO(3)): G' = Q_8 is non-abelian with G'' = {0, 12};
         any involution in SO(3) has centralizer O(2), whose commutator subgroup is cyclic (abelian),
         forcing phi(G'') = phi({0, 12}) = {+I_3} (LT-116 Center Symmetry Obstruction!).
    """
    inv, center, comms, conj_classes, orders, nc_ord, intercalates = _verify_common_group_axioms(T)
    assert center == [0, 12]
    z_idx = 12
    assert int(T[z_idx, z_idx]) == 0
    for y in range(24):
        assert int(T[z_idx, y]) == (y + 12) % 24
    assert len(comms) == 8  # G' = Q_8
    # Verify G'' = [G', G'] = Z = {0, 12}
    g2_comms = sorted({int(T[T[a, b], inv[T[b, a]]]) for a in comms for b in comms})
    assert g2_comms == [0, 12], f"Expected 2T'' = Z = [0, 12], got {g2_comms}"
    assert len(conj_classes) == 7
    assert orders == {1: 1, 2: 1, 3: 8, 4: 6, 6: 8}
    assert nc_ord == 408
    z_anti_ord = int(np.sum((T != T.T) & (T == T[z_idx, T.T])))
    assert z_anti_ord == 24  # Exact 12 unordered z-anti-commuting pairs inside Q_8!

    # 1. Faithful SU(2) & SO(4) embedding via left quaternion multiplication
    rho_so4 = np.array([_quat_left_mat4(q) for q in quats], dtype=np.float64)
    for g in range(24):
        M = rho_so4[g]
        assert np.allclose(M.T @ M, np.eye(4), atol=1e-12)
        assert abs(np.linalg.det(M) - 1.0) < 1e-12
        for h in range(24):
            assert np.allclose(rho_so4[g] @ rho_so4[h], rho_so4[int(T[g, h])], atol=1e-12)
    for g in range(24):
        for h in range(g + 1, 24):
            assert np.linalg.norm(rho_so4[g] - rho_so4[h]) > 1e-6
    assert np.allclose(rho_so4[z_idx], -np.eye(4), atol=1e-12)

    # 2. Exact 2-to-1 quotient homomorphism 2T -> A_4 subset SO(3) killing z -> +I_3
    rho_a4_so3 = np.array([_quat_to_so3(q) for q in quats], dtype=np.float64)
    for g in range(24):
        R = rho_a4_so3[g]
        assert np.allclose(R.T @ R, np.eye(3), atol=1e-12)
        assert abs(np.linalg.det(R) - 1.0) < 1e-12
        assert np.allclose(rho_a4_so3[g], rho_a4_so3[(g + 12) % 24], atol=1e-12)
        for h in range(24):
            assert np.allclose(rho_a4_so3[g] @ rho_a4_so3[h], rho_a4_so3[int(T[g, h])], atol=1e-12)
    assert np.allclose(rho_a4_so3[z_idx], np.eye(3), atol=1e-12)
    # Exactly 12 distinct SO(3) matrices (faithful on 2T/Z ~= A_4)
    for g in range(12):
        for h in range(g + 1, 12):
            assert np.linalg.norm(rho_a4_so3[g] - rho_a4_so3[h]) > 1e-6

    return {
        "group": "2T",
        "order": 24,
        "center": center,
        "z_idx": z_idx,
        "commutator_subgroup_order": len(comms),
        "second_derived_subgroup": g2_comms,
        "n_conjugacy_classes": len(conj_classes),
        "irrep_degrees": "1^3, 2^3, 3^1",
        "central_quotient": "A_4 (non-abelian, order 12, faithfully embeds in SO(3))",
        "element_orders": orders,
        "nc_ord": nc_ord,
        "nc_unord": nc_ord // 2,
        "z_anti_ord": z_anti_ord,
        "z_anti_unord": z_anti_ord // 2,
        "intercalates": intercalates,
        "faithful_embeddings": {"SU2": True, "SO3": False, "SO4": True, "U1": False},
        "obstruction_witness": {
            "so3_obstruction": "Unique central involution z=12 lies in (2T)'' = [Q_8, Q_8]; C_{SO(3)}(involution) ~= O(2) has abelian derived subgroup -> every phi: 2T -> SO(3) forces phi(z) = +I_3 (LT-116)",
        },
    }


def verify_s4_algebra(T: np.ndarray, perms: list[tuple[int, ...]], rho_so3: np.ndarray) -> dict:
    """
    Complete programmatic verification of S_4 ~= O (order 24):
      1. Group axioms, trivial center Z = {0}, commutator subgroup G' = A_4 (order 12), G'' = V_4 (order 4)
      2. Element orders {1: 1, 2: 9, 3: 8, 4: 6}, 5 conjugacy classes, 1296 intercalates
      3. Faithful embeddings S_4 -> SO(3) and S_4 -> SO(4) (diag(R, 1))
      4. Obstruction proof (ZERO non-abelian S_4 -> SU(2)):
         V_4 = {e, v1, v2, v3} has 3 conjugate involutions satisfying v1 * v2 = v3;
         since SU(2) has a unique involution -I (central), all 3 map to the same element of {+I, -I},
         which forces phi(V_4) = {+I}; then S_4/V_4 ~= S_3 is generated by involutions mapping into {+I, -I},
         so EVERY homomorphism S_4 -> SU(2) is abelian with image subset {+I, -I} (factors through sgn)!
    """
    inv, center, comms, conj_classes, orders, nc_ord, intercalates = _verify_common_group_axioms(T)
    assert center == [0]
    assert len(comms) == 12  # A_4
    g2_comms = sorted({int(T[T[a, b], inv[T[b, a]]]) for a in comms for b in comms})
    # Close g2_comms under multiplication to confirm V_4 (order 4)
    v4_set = set(g2_comms)
    changed = True
    while changed:
        changed = False
        for x in list(v4_set):
            for y in list(v4_set):
                xy = int(T[x, y])
                if xy not in v4_set:
                    v4_set.add(xy)
                    changed = True
    v4 = sorted(v4_set)
    assert len(v4) == 4 and v4[0] == 0
    v4_nonid = [v for v in v4 if v != 0]
    assert len(v4_nonid) == 3
    # Verify all 3 non-identity elements of V_4 are involutions, mutually conjugate in S_4, and v1*v2 = v3
    for v in v4_nonid:
        assert int(T[v, v]) == 0
    v4_conj = sorted({int(T[T[x, v4_nonid[0]], inv[x]]) for x in range(24)})
    assert v4_conj == v4_nonid
    assert int(T[v4_nonid[0], v4_nonid[1]]) == v4_nonid[2]

    assert len(conj_classes) == 5
    assert orders == {1: 1, 2: 9, 3: 8, 4: 6}
    assert nc_ord == 456

    # Faithful SO(3) and SO(4) verification
    for g in range(24):
        for h in range(24):
            assert np.allclose(rho_so3[g] @ rho_so3[h], rho_so3[int(T[g, h])], atol=1e-12)
    for g in range(24):
        for h in range(g + 1, 24):
            assert np.linalg.norm(rho_so3[g] - rho_so3[h]) > 1e-6

    rho_so4 = np.zeros((24, 4, 4), dtype=np.float64)
    for g in range(24):
        rho_so4[g, :3, :3] = rho_so3[g]
        rho_so4[g, 3, 3] = 1.0
        assert np.allclose(rho_so4[g].T @ rho_so4[g], np.eye(4), atol=1e-12)
        assert abs(np.linalg.det(rho_so4[g]) - 1.0) < 1e-12
    for g in range(24):
        for h in range(24):
            assert np.allclose(rho_so4[g] @ rho_so4[h], rho_so4[int(T[g, h])], atol=1e-12)

    return {
        "group": "S_4",
        "order": 24,
        "center": center,
        "z_idx": None,
        "commutator_subgroup_order": len(comms),
        "v4_subgroup": v4,
        "v4_nonid": v4_nonid,
        "n_conjugacy_classes": len(conj_classes),
        "irrep_degrees": "1^2, 2^1, 3^2",
        "central_quotient": "S_4 (trivial center; normal quotients S_4/V_4 ~= S_3, S_4/A_4 ~= Z_2)",
        "element_orders": orders,
        "nc_ord": nc_ord,
        "nc_unord": nc_ord // 2,
        "z_anti_ord": 0,
        "z_anti_unord": 0,
        "intercalates": intercalates,
        "faithful_embeddings": {"SU2": False, "SO3": True, "SO4": True, "U1": False},
        "obstruction_witness": {
            "su2_obstruction": f"V_4 non-identity elements {v4_nonid} are 3 conjugate involutions with v1*v2=v3; SU(2) has unique central involution -I -> phi(V_4)=+I, and transpositions generating S_4/V_4 ~= S_3 map into {{+I,-I}} -> EVERY S_4 -> SU(2) is abelian through sgn",
        },
    }


def make_2t_table() -> tuple[np.ndarray, dict]:
    T, quats = _make_2t_raw()
    meta = verify_2t_algebra(T, quats)
    return T, meta


def make_s4_table() -> tuple[np.ndarray, dict]:
    T, perms, rho_so3 = _make_s4_raw()
    meta = verify_s4_algebra(T, perms, rho_so3)
    return T, meta


def s4_v4_nonid_indices() -> list[int]:
    """Exact indices of the 3 non-identity elements of the minimal normal subgroup V_4 < S_4."""
    T, perms, rho_so3 = _make_s4_raw()
    meta = verify_s4_algebra(T, perms, rho_so3)
    return list(meta["v4_nonid"])


def make_random24_table(seed: int, split_idx: int = 0) -> np.ndarray:
    """Balanced 24x24 non-Latin random table (exact 24 occurrences of each class 0..23) -- leak detector."""
    rng = np.random.default_rng([20261126, 77724, int(seed), int(split_idx)])
    vals = np.repeat(np.arange(24, dtype=np.int64), 24)
    rng.shuffle(vals)
    return vals.reshape(24, 24)


def group_z_idx(group_name: str) -> int | None:
    if group_name == "2T":
        return 12
    return None


def central_quotient_coset_id(group_name: str, y: np.ndarray) -> np.ndarray | None:
    """For 2T, exact central-quotient coset 2T / {+1,-1} ~= A_4 (12 cosets): y % 12, fiber {y, (y+12)%24}."""
    if group_name == "2T":
        return np.asarray(y, dtype=np.int64) % 12
    return None


def verify_2t_quotient_homomorphism(T_2t: np.ndarray) -> None:
    z = 12
    N = T_2t.shape[0]
    assert N == 24
    c = central_quotient_coset_id("2T", np.arange(N))
    assert len(set(c.tolist())) == 12
    for y in range(N):
        assert c[y] == c[int(T_2t[z, y])]
    qmap: dict[tuple[int, int], int] = {}
    for a in range(N):
        for b in range(N):
            key = (int(c[a]), int(c[b]))
            val = int(c[int(T_2t[a, b])])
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


def decode_mask_hex(hex_str: str, n: int = 24) -> np.ndarray:
    val = int(hex_str, 16)
    flat = np.array([(val >> i) & 1 for i in range(n * n)], dtype=bool)
    return flat.reshape(n, n)


# =============================================================================
# Exact HiGHS MILP Balanced Split Solver for Order 24 (N=24, 576 cells)
# =============================================================================

def _solve_balanced_split_milp(
    table: np.ndarray,
    rng: np.random.Generator,
    k_per_row: int,
    exact_rev_nc: int | None,
    z_idx: int | None = None,
    exact_cxc: int | None = None,
    used_masks: list[np.ndarray] | None = None,
) -> np.ndarray:
    """
    Construct an EXACT balanced 24 x 24 boolean mask `held` via HiGHS MILP:
      - Every row g1 has exactly `k_per_row` held-out entries
      - Every col g2 has exactly `k_per_row` held-out entries
      - Every output class y in 0..23 has exactly `k_per_row` held-out entries
      - NEVER holds out both (g, h) and (h, g) for any non-commuting pair
      - Exact `rev_nc` and (on 2T) `cxc` counts when specified.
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
        nc_pairs = [(a, b) for a in range(N) for b in range(a + 1, N) if noncomm[a, b]]
        pair_lo = 1 if exact_rev_nc == len(nc_pairs) else 0
        nc_cells = []
        for a, b in nc_pairs:
            add_con([a * N + b, b * N + a], pair_lo, 1)
            nc_cells.extend([a * N + b, b * N + a])
        if pair_lo == 0:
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
        options={"mip_rel_gap": 0.80, "time_limit": 15.0},
    )
    if not res.success:
        raise RuntimeError(
            f"MILP failed to find balanced split: N={N}, k={k_per_row}, nc={exact_rev_nc}, cxc={exact_cxc} ({res.message})"
        )
    held = np.round(res.x).astype(bool).reshape(N, N)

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


def make_order24_splits(
    table: np.ndarray,
    group_name: str,
    seed: int,
    n_witnessed: int = 1,
    n_one_orient: int = 1,
) -> list[dict]:
    """
    Order 24 (`2T`, `S_4`) strictly balanced HiGHS MILP splits (row = col = class = k):
      - `witnessed`: k=9 (216 held-out = 37.50%, 360 train = 62.50%):
          * 2T:  exact 136/204 unordered NC pairs held out in 1 orientation (68 witnessed in BOTH), cxc=2/4
          * S_4: exact 152/228 unordered NC pairs held out in 1 orientation (76 witnessed in BOTH)
      - `1-orient`:  k=12 (288 held-out = 50.00%, 288 train = 50.00%):
          * 2T:  exact 204/204 ALL unordered NC pairs held out in 1 orientation (0 two-orient witnesses!), cxc=2/4
          * S_4: exact 228/228 ALL unordered NC pairs held out in 1 orientation (0 two-orient witnesses!)
    """
    assert group_name in ("2T", "S_4")
    g_tag = sum(ord(c) for c in group_name)
    rng = np.random.default_rng([20261126, 42424, g_tag, int(seed)])
    used: list[np.ndarray] = []
    splits = []
    idx = 0
    wit_nc = 136 if group_name == "2T" else 152
    one_nc = 204 if group_name == "2T" else 228
    z_idx = group_z_idx(group_name)
    cxc_val = 2 if group_name == "2T" else None

    for _ in range(n_witnessed):
        m = _solve_balanced_split_milp(
            table, rng, k_per_row=9, exact_rev_nc=wit_nc, z_idx=z_idx, exact_cxc=cxc_val, used_masks=used,
        )
        used.append(m)
        splits.append(_pack_split(table, group_name, m, idx, "witnessed"))
        idx += 1
    for _ in range(n_one_orient):
        m = _solve_balanced_split_milp(
            table, rng, k_per_row=12, exact_rev_nc=one_nc, z_idx=z_idx, exact_cxc=cxc_val, used_masks=used,
        )
        used.append(m)
        splits.append(_pack_split(table, group_name, m, idx, "1-orient"))
        idx += 1
    return splits


def make_random24_splits(seed: int, n_splits: int = 1) -> list[tuple[np.ndarray, dict]]:
    """Balanced random 24x24 table leak-detector splits matching witnessed k=9 (216 held-out / 360 train)."""
    out = []
    for idx in range(n_splits):
        tab = make_random24_table(seed, split_idx=idx)
        rng = np.random.default_rng([20261126, 62424, int(seed), int(idx)])
        m = _solve_balanced_split_milp(tab, rng, k_per_row=9, exact_rev_nc=None, z_idx=None, exact_cxc=None, used_masks=None)
        out.append((tab, _pack_split(tab, "random_24", m, idx, "random_24")))
    return out


def latin_square_baseline(table: np.ndarray, mask: np.ndarray) -> dict:
    """Deterministic iterative Latin-square constraint propagation (naked singles) on held-out mask."""
    N = table.shape[0]
    known = np.where(mask, -1, table).copy()
    cands: dict[tuple[int, int], set[int]] = {}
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


def make_shared_codebook(seed: int, n_classes: int = 24, real_dim: int = 24, unit_norm_scale: float = 0.8) -> np.ndarray:
    """Generate `n_classes` exact mutually orthogonal codewords in R^24, shared bit-for-bit across all arms."""
    assert real_dim >= n_classes and real_dim % 4 == 0
    rng = np.random.default_rng([20261126, 27184, int(n_classes), int(seed)])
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
    T2t, meta_2t = make_2t_table()
    Ts4, meta_s4 = make_s4_table()
    verify_2t_quotient_homomorphism(T2t)
    print("=== 2T (Binary Tetrahedral ~= SL(2,3)) VERIFIED ===")
    print(json.dumps(meta_2t, indent=2))
    print("\n=== S_4 (Octahedral O ~= S_4) VERIFIED ===")
    print(json.dumps(meta_s4, indent=2))

    for gname, tab in [("2T", T2t), ("S_4", Ts4)]:
        ts = time.time()
        sps = make_order24_splits(tab, gname, seed=101, n_witnessed=1, n_one_orient=1)
        for sp in sps:
            lb = latin_square_baseline(tab, sp["mask"])
            print(
                f"{gname:4s} {sp['split_type']:9s}: tr={len(sp['train_pairs'])} ho={len(sp['heldout_pairs'])} "
                f"rev_nc={sp['n_rev_noncomm']} rev_za={sp['n_rev_z_anti']} cxc={sp['center_x_center_held']} "
                f"latin_forced={lb['latin_forced_acc']:.4f} latin_unif={lb['latin_uniform_cand_acc']:.4f}"
            )
        print(f"  split solve time: {time.time() - ts:.2f}s")

    ts = time.time()
    rtab, rsp = make_random24_splits(101, n_splits=1)[0]
    print(f"random_24: tr={len(rsp['train_pairs'])} ho={len(rsp['heldout_pairs'])} ({time.time() - ts:.2f}s)")
    print(f"Total algebraic & split verification elapsed: {time.time() - t0:.2f}s")
