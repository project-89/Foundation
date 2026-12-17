"""Off-panel unit and physics verification checks for wave_probing.py and wave_probing_study.py.

Uses fabricated off-panel fixtures and structural spec checks ONLY (never runs the locked panels).
Verifies every R1 physics & methodology requirement:
1. Exact simplex conservation and unit total hub gate sum.
2. Variational free-energy monotonic descent F'(t) <= 0 at fixed alignments.
3. Exact log-K integration without artificial floor bias down to K ~ 1e-18 (r=6, eps=0 check).
4. Analytical capacity calibration (r=10 decay bound & r=24 equilibrium).
5. Permutation equivariance and sign-conjugate equivariance.
6. Non-conjugate uniqueness of all 12 parent configurations in Panel A and Panel B.
7. Counterbalanced Panel B t=0 shortcuts (every forward AND inverse shortcut <= 50%).
8. Hidden 2-hop initial 1-hop state & velocity indistinguishability across paired twins.
9. Linearized stability (max Jacobian Re(eig) <= 0, exact -4K restoring rate) AND exact
   swapped/sham field transformations for rival_swap and rival_sign_sham.
10. Consistent commitment-conditioned capital (unsettled equal_share gets C_committed == 0.0).
11. Panel C exact t_prep timestamp indexing check.
12. Independent SciPy DOP853 stability-window agreement in log-K coordinates.
"""
from __future__ import annotations

import numpy as np
from scipy.integrate import solve_ivp

import wave_probing as wp
import wave_probing_study as wps


def test_simplex_and_gate_conservation():
    rng = np.random.default_rng(101)
    phi = rng.uniform(-np.pi, np.pi, size=(5, wp.N_NODES))
    K = rng.uniform(0.5, 6.0, size=(5, wp.N_EDGES))
    x = rng.dirichlet([1.0, 1.0, 1.0], size=5)
    s = wp.pack_state(phi, K, x)
    om = wp.make_omega(rng.uniform(-1.0, 1.0, size=(5, 3)))
    for eps in (0.0, 0.4, 0.6):
        g = wp.compute_gates(K[:, :3], x, eps)
        np.testing.assert_allclose(g.sum(axis=1), 1.0, atol=1e-14)
        ds = wp.field(s, omega=om, r=24.0, eps=eps)
        dx = ds[:, wp.N_NODES + wp.N_EDGES :]
        np.testing.assert_allclose(dx.sum(axis=1), 0.0, atol=1e-13)


def test_variational_free_energy_monotone():
    phi = np.zeros((1, wp.N_NODES))
    phi[0, wp.U_NODES] = [0.2, 0.5, 0.1]
    K = np.full((1, wp.N_EDGES), 3.0)
    K[0, :3] = [2.0, 4.5, 1.2]
    x = np.array([[0.25, 0.50, 0.25]])
    ls = wp.state_to_log_state(wp.pack_state(phi, K, x))
    om = np.zeros((1, wp.N_NODES))
    r, eps, dt = 24.0, 0.6, 0.01
    prev_F = wp.hub_free_energy_batch(wp.log_state_to_state(ls), r, eps)[0]
    for _ in range(200):
        d1 = wp.field_log(ls, omega=om, r=r, eps=eps)
        d1[:, :wp.N_NODES] = 0.0
        mid = ls + 0.5 * dt * d1
        d2 = wp.field_log(mid, omega=om, r=r, eps=eps)
        d2[:, :wp.N_NODES] = 0.0
        ls = ls + dt * d2
        cur_F = wp.hub_free_energy_batch(wp.log_state_to_state(ls), r, eps)[0]
        assert cur_F <= prev_F + 1e-11, f"Free energy increased: {prev_F} -> {cur_F}"
        prev_F = cur_F


def test_log_k_exact_sparse_decay():
    """Verify log-K integration reproduces exact idle decay down to K ~ 1e-18 (r=6, T=240),
    with ZERO artificial clamping bias (directly addresses R1 P1 #4)."""
    phi = np.zeros((1, wp.N_NODES))
    phi[0, wp.U_NODES] = np.pi / 2.0  # cos = 0 on bridges
    K = np.full((1, wp.N_EDGES), 2.0)
    x = np.full((1, 3), 1.0 / 3.0)
    ls = wp.state_to_log_state(wp.pack_state(phi, K, x))
    om = np.zeros((1, wp.N_NODES))
    # Integrate to T = 240 at r = 6 -> K(240) = 2.0 * exp(-240/6) = 8.4967e-18
    dt = 0.05
    for _ in range(int(round(240.0 / dt))):
        d1 = wp.field_log(ls, omega=om, r=6.0, eps=0.0, gate_mode="equal")
        d1[:, :wp.N_NODES] = 0.0
        mid = ls + 0.5 * dt * d1
        d2 = wp.field_log(mid, omega=om, r=6.0, eps=0.0, gate_mode="equal")
        d2[:, :wp.N_NODES] = 0.0
        ls = ls + dt * d2
    expected_logK = np.log(2.0) - 240.0 / 6.0
    actual_logK = ls[0, wp.N_NODES : wp.N_NODES + 3]
    np.testing.assert_allclose(actual_logK, expected_logK, atol=1e-12)
    assert float(np.exp(actual_logK[0])) < 1e-17


def test_analytical_capacity_calibration():
    phi_al = np.zeros((1, wp.N_NODES))
    om = np.zeros((1, wp.N_NODES))
    s_al = wp.pack_state(phi_al, np.full((1, wp.N_EDGES), 2.0), np.full((1, 3), 1.0 / 3.0))
    res_10 = wp.simulate(s_al, om, None, r=10.0, eps=0.0, t_flip=0.0, t_end=80.0, dt=0.025, gate_mode="equal")
    res_24 = wp.simulate(s_al, om, None, r=24.0, eps=0.0, t_flip=0.0, t_end=240.0, dt=0.025, gate_mode="equal")
    lean_bound_10 = 2.0 * np.exp(wp.ETA * (1.0 / 6.0 - 2.0 / 10.0) * 80.0)
    assert res_10["states"][0, -1, wp.N_NODES : wp.N_NODES + 3].max() < lean_bound_10
    expected_24 = wp.k_equilibrium(24.0, 1.0 / 3.0)
    np.testing.assert_allclose(res_24["states"][0, -1, wp.N_NODES : wp.N_NODES + 3], expected_24, atol=5e-3)


def test_permutation_and_conjugation_equivariance():
    phi = np.zeros((1, wp.N_NODES))
    K = np.full((1, wp.N_EDGES), 10.0)
    K[0, :3] = [5.5, 1.4, 1.8]
    x = np.array([[0.75, 0.15, 0.10]])
    d = np.array([[3.5, 0.0, 4.2]])
    s0 = wp.pack_state(phi, K, x)
    om0 = wp.make_omega(d)
    out0 = wp.simulate(s0, om0, None, r=24.0, eps=0.6, t_flip=0.0, t_end=25.0, dt=0.025)

    # 1. Cyclic branch rotation
    K_rot = K.copy(); K_rot[0, :3] = K[0, [2, 0, 1]]
    out1 = wp.simulate(wp.pack_state(phi, K_rot, x[:, [2, 0, 1]]), wp.make_omega(d[:, [2, 0, 1]]),
                       None, r=24.0, eps=0.6, t_flip=0.0, t_end=25.0, dt=0.025)
    np.testing.assert_allclose(out1["states"][0, -1, wp.N_NODES : wp.N_NODES + 3],
                               out0["states"][0, -1, wp.N_NODES : wp.N_NODES + 3][[2, 0, 1]], atol=1e-12)

    # 2. Global sign conjugation (-phi, -omega) preserves K and x exactly
    out_conj = wp.simulate(wp.pack_state(-phi, K, x), -om0, None, r=24.0, eps=0.6, t_flip=0.0, t_end=25.0, dt=0.025)
    np.testing.assert_allclose(out_conj["states"][0, -1, wp.N_NODES:], out0["states"][0, -1, wp.N_NODES:], atol=1e-13)


def test_parent_worlds_non_conjugate_and_panel_b_counterbalanced():
    """Verify NO two parent configurations in Panel A or Panel B are sign-conjugates or permutations,
    and verify ALL forward and inverse t=0 shortcuts in Panel B are <= 0.50."""
    def _canonical_key(vec3):
        # Canonicalize up to branch permutation AND global sign negation
        t1 = tuple(sorted(round(float(v), 6) for v in vec3))
        t2 = tuple(sorted(round(float(-v), 6) for v in vec3))
        return min(t1, t2)

    rows_a = wps.build_panel_a_spec()
    keys_a = set()
    for p in range(12):
        rep = [r for r in rows_a if r["parent"] == p][0]
        keys_a.add((_canonical_key(rep["d_post_vec"]), round(rep["d_prep"], 6)))
    assert len(keys_a) == 12, f"Duplicate/conjugate parent in Panel A: {len(keys_a)}"

    rows_b = wps.build_panel_b_spec()
    keys_b = set()
    for p in range(12):
        rep = [r for r in rows_b if r["parent"] == p][0]
        keys_b.add((_canonical_key(rep["d_post_vec"]), round(rep["phi_off"], 6)))
    assert len(keys_b) == 12, f"Duplicate/conjugate parent in Panel B: {len(keys_b)}"

    # Check ALL forward & inverse t=0 shortcuts in Panel B are <= 0.50!
    s0, _, inc = wps.initial_panel_b(rows_b)
    phi0, K0, x0 = wp.unpack_state(s0)
    g0 = wp.compute_gates(K0[:, :3], x0, wps.PRIMARY_EPS)
    cos0 = np.cos(phi0[:, wp.U_NODES] - phi0[:, 0:1])
    good = np.array([r["good"] for r in rows_b], dtype=np.int64)
    r_idx = np.arange(len(rows_b))
    r1, r2 = (inc + 1) % 3, (inc + 2) % 3
    shortcut_accs = [
        np.mean(np.argmax(K0[:, :3], axis=1) == good),
        np.mean(np.argmin(K0[:, :3], axis=1) == good),
        np.mean(np.argmax(g0 * K0[:, :3], axis=1) == good),
        np.mean(np.argmin(g0 * K0[:, :3], axis=1) == good),
        np.mean(np.argmin(cos0, axis=1) == good),
        np.mean(np.where(K0[r_idx, r1] > K0[r_idx, r2], r1, r2) == good),
        np.mean(np.where(K0[r_idx, r1] < K0[r_idx, r2], r1, r2) == good),
        np.mean(np.where(cos0[r_idx, r1] > cos0[r_idx, r2], r1, r2) == good),
        np.mean(np.where(cos0[r_idx, r1] < cos0[r_idx, r2], r1, r2) == good),
    ]
    assert max(shortcut_accs) <= 0.50 + 1e-12, f"Shortcut leaked in Panel B: {shortcut_accs}"


def test_hidden_2hop_initial_indistinguishability():
    phi = np.zeros((2, wp.N_NODES))
    K = np.full((2, wp.N_EDGES), 10.0)
    K[:, :3] = [6.0, 1.3, 1.3]
    x = np.tile([[0.90, 0.05, 0.05]], (2, 1))
    s = wp.pack_state(phi, K, x)
    om = wp.make_omega(np.array([[4.5, 0.0, -4.5], [4.5, -4.5, 0.0]]))
    ds = wp.field(s, omega=om, r=24.0, eps=0.6)
    np.testing.assert_allclose(ds[0, :4], ds[1, :4], atol=1e-15)
    np.testing.assert_allclose(ds[0, wp.U_NODES], ds[1, wp.U_NODES], atol=1e-15)
    np.testing.assert_allclose(ds[0, wp.N_NODES:], ds[1, wp.N_NODES:], atol=1e-15)
    assert not np.allclose(ds[0, 9:12], ds[1, 9:12])


def test_causal_routing_stability_and_exact_values():
    """Directly verify linearized stability (Re(eig) <= 0, exact -4K restoring rate) AND
    exact field values for both rival_swap (reciprocal cross-wiring) and rival_sign_sham."""
    K_val = 11.0
    K = np.full((1, wp.N_EDGES), K_val)
    K[0, :3] = [6.0, 1.3, 1.3]
    x = np.array([[0.90, 0.05, 0.05]])
    om = wp.make_omega(np.array([[4.5, 0.0, -4.5]]))
    inc = np.array([0])

    # 1. Numerical phase Jacobian around phi=0 for intact, rival_swap, rival_sign_sham
    eps_fd = 1e-7
    for rmode in ("intact", "rival_swap", "rival_sign_sham"):
        J = np.zeros((wp.N_NODES, wp.N_NODES))
        for j in range(wp.N_NODES):
            p_plus = np.zeros((1, wp.N_NODES)); p_plus[0, j] = eps_fd
            p_minus = np.zeros((1, wp.N_NODES)); p_minus[0, j] = -eps_fd
            f_plus = wp.field(wp.pack_state(p_plus, K, x), omega=om, r=24.0, eps=0.6,
                              route_mode=rmode, incumbent=inc)[0, :wp.N_NODES]
            f_minus = wp.field(wp.pack_state(p_minus, K, x), omega=om, r=24.0, eps=0.6,
                               route_mode=rmode, incumbent=inc)[0, :wp.N_NODES]
            J[:, j] = (f_plus - f_minus) / (2.0 * eps_fd)
        # Exact reciprocal symmetry -> J is symmetric negative semidefinite!
        np.testing.assert_allclose(J, J.T, atol=1e-8)
        eigs = np.linalg.eigvalsh(J)
        assert eigs.max() <= 1e-8, f"Unstable mode in {rmode}: max eig = {eigs.max()}"
        # Verify exact restoring rate -4*K on the interior-vs-interface dipole mode of a rival
        # In intact/sham: u1 (8) vs {v1,a1,b1} (9,10,11). In swap: u2 (12) vs {v1,a1,b1} (9,10,11).
        u_idx = 12 if rmode == "rival_swap" else 8
        delta = 1e-5
        phi_d = np.zeros((1, wp.N_NODES))
        phi_d[0, 9:12] = delta
        dphi = wp.field(wp.pack_state(phi_d, K, x), omega=np.zeros_like(om), r=24.0, eps=0.6,
                        route_mode=rmode, incumbent=inc)[0, :wp.N_NODES]
        rate = (dphi[9] - dphi[u_idx]) / delta
        # Note: d(v1 - u) = -K*delta - (3*K*delta) = -4*K*delta (exact!)
        np.testing.assert_allclose(rate, -4.0 * K_val, rtol=1e-4)

    # 2. Exact transformation checks:
    # rival_sign_sham negates rival detunings (leaving hub, inc, K, x untouched at phi=0)
    f_int = wp.field(wp.pack_state(np.zeros((1, wp.N_NODES)), K, x), omega=om, r=24.0, eps=0.6, route_mode="intact", incumbent=inc)
    f_shm = wp.field(wp.pack_state(np.zeros((1, wp.N_NODES)), K, x), omega=om, r=24.0, eps=0.6, route_mode="rival_sign_sham", incumbent=inc)
    np.testing.assert_allclose(f_shm[0, 13:16], -f_int[0, 13:16], atol=1e-14)
    np.testing.assert_allclose(f_shm[0, 5:8], f_int[0, 5:8], atol=1e-14)

    # rival_swap routes interior torque of S_2 onto u_1 and S_1 onto u_2!
    phi_t = np.zeros((1, wp.N_NODES))
    phi_t[0, 13:16] = 0.3  # perturb S_2 only
    f_sw = wp.field(wp.pack_state(phi_t, K, x), omega=np.zeros_like(om), r=24.0, eps=0.6, route_mode="rival_swap", incumbent=inc)
    # u_1 (node 8) now feels +3*K*sin(0.3); u_2 (node 12) feels 0!
    np.testing.assert_allclose(f_sw[0, 8], 3.0 * K_val * np.sin(0.3), atol=1e-12)
    np.testing.assert_allclose(f_sw[0, 12], 0.0, atol=1e-12)


def test_committed_capital_penalizes_unsettled():
    """Directly verify unsettled trajectories (like equal_share) get C_committed == 0.0 (R1 P1 #5)."""
    phi = np.zeros((1, wp.N_NODES))
    K = np.full((1, wp.N_EDGES), 3.0)
    x = np.full((1, 3), 1.0 / 3.0)
    s = wp.pack_state(phi, K, x)
    res = wp.simulate(s, np.zeros((1, wp.N_NODES)), None, r=24.0, eps=0.0,
                      t_flip=0.0, t_end=15.0, dt=0.025, gate_mode="equal")
    assert not res["stable"][0] and res["winner"][0] == -1
    m = wp.evaluate_state_metrics(res["states"][:, -1, :], 24.0, 0.0, gate_mode="equal",
                                  stable=res["stable"], winner=res["winner"])
    assert m["C_committed"][0] == 0.0
    assert m["C_top_branch"][0] > 0.1  # diagnostic still recorded separately


def test_t_prep_timestamp_indexing():
    """Verify times.index(t_prep) hits the exact t_prep state (R1 P1 #3)."""
    s = wp.pack_state(np.zeros((1, wp.N_NODES)), np.full((1, wp.N_EDGES), 3.0), np.array([[0.8, 0.1, 0.1]]))
    om = wp.make_omega(np.array([[0.0, 0.0, 0.0]]))
    t_prep = 20.0
    res = wp.simulate(s, om, om, r=24.0, eps=0.6, t_flip=t_prep, t_end=30.0, dt=0.025,
                      sample_times=(0.9 * t_prep, t_prep, 30.0))
    idx_prep = res["times"].index(t_prep)
    assert idx_prep == 2 and res["times"][idx_prep] == t_prep
    # Match direct run to t_prep
    res_direct = wp.simulate(s, om, om, r=24.0, eps=0.6, t_flip=t_prep, t_end=t_prep, dt=0.025)
    np.testing.assert_allclose(res["states"][:, idx_prep, :], res_direct["states"][:, -1, :], atol=1e-14)


def test_independent_dop853_stability_window():
    phi = np.zeros((1, wp.N_NODES))
    phi[0, 5:8] = 0.25
    K = np.full((1, wp.N_EDGES), 10.0)
    K[0, :3] = [5.8, 1.3, 1.3]
    x = np.array([[0.88, 0.06, 0.06]])
    s0 = wp.pack_state(phi, K, x)
    om = wp.make_omega(np.array([[4.5, 0.0, -4.5]]))
    t_end = 40.0
    res = wp.simulate(s0, om, om, r=24.0, eps=0.6, t_flip=0.0, t_end=t_end, dt=0.0125)
    t_eval = np.linspace(t_end - 10.0, t_end, 21)
    ls0 = wp.state_to_log_state(s0)[0]
    sol = solve_ivp(lambda _t, y: wp.field_log(y[None, :], omega=om, r=24.0, eps=0.6)[0],
                    (0.0, t_end), ls0, method="DOP853", t_eval=t_eval, rtol=1e-10, atol=1e-12)
    assert sol.success
    win_dop = wp.log_state_to_state(sol.y.T)[None, :, :]
    st_dop, w_dop = wp.classify_stability_window(win_dop, eps=0.6)
    assert bool(st_dop[0]) == bool(res["stable"][0]) and int(w_dop[0]) == int(res["winner"][0])
    max_K_err = float(np.max(np.abs(res["states"][0, -1, wp.N_NODES : wp.N_NODES + wp.N_EDGES] -
                                    win_dop[0, -1, wp.N_NODES : wp.N_NODES + wp.N_EDGES])))
    assert max_K_err < 5e-4, f"DOP853 K discrepancy: {max_K_err}"


def test_json_bool_roundtrip():
    """Verify encode_json preserves Python & NumPy booleans (never turning bool into int, R2 P1 #4)."""
    import json
    obj = dict(flag_t=True, flag_f=False, np_t=np.bool_(True), np_f=np.bool_(False), count=1, zero=0)
    raw = wps.encode_json(obj)
    parsed = json.loads(raw.decode("utf-8"))
    assert parsed["flag_t"] is True and parsed["flag_f"] is False
    assert parsed["np_t"] is True and parsed["np_f"] is False
    assert parsed["count"] == 1 and type(parsed["count"]) is int
    assert wps.encode_json(parsed) == raw


def test_topology_aware_swap_metrics():
    """Verify rival_swap state scored with route_mode='rival_swap' matches relabeled intact graph (R2 P1 #3)."""
    rng = np.random.default_rng(19)
    phi = rng.uniform(-0.5, 0.5, size=(1, wp.N_NODES))
    K = rng.uniform(1.0, 10.0, size=(1, wp.N_EDGES))
    K[0, :3] = [0.2, 6.2, 0.3]  # stably committed to branch 1 (u1 wired to S2 under inc=0 swap!)
    x = np.array([[0.01, 0.98, 0.01]])
    s_swap = wp.pack_state(phi, K, x)
    stb = np.array([True])
    win = np.array([1])
    m_sw = wp.evaluate_state_metrics(s_swap, 24.0, 0.6, stable=stb, winner=win,
                                     route_mode="rival_swap", incumbent=np.array([0]))

    # Construct the physically isomorphic intact graph by swapping interiors S1 (9..11) <-> S2 (13..15)
    # and swapping branch-1 vs branch-2 internal edge weights (edges 3+6..3+12 <-> 3+12..3+18)
    phi_iso = phi.copy()
    phi_iso[0, 9:12], phi_iso[0, 13:16] = phi[0, 13:16].copy(), phi[0, 9:12].copy()
    K_iso = K.copy()
    # Edge indices: branch 1 interior = 9..14 (u1-S1 = 9..11, S1 tri = 12..14);
    #               branch 2 interior = 15..20 (u2-S2 = 15..17, S2 tri = 18..20).
    # In SWAP_TABLES[0]: edges 9..11 connect u2 to S1; edges 15..17 connect u1 to S2!
    # So in the isomorphic intact graph, u1-to-newS1 has weights K[15..17], newS1 tri has K[18..20],
    # u2-to-newS2 has weights K[9..11], newS2 tri has K[12..14].
    K_iso[0, 9:15], K_iso[0, 15:21] = K[0, 15:21].copy(), K[0, 9:15].copy()
    s_iso = wp.pack_state(phi_iso, K_iso, x)
    m_iso = wp.evaluate_state_metrics(s_iso, 24.0, 0.6, stable=stb, winner=win, route_mode="intact")
    np.testing.assert_allclose(m_sw["C_committed"], m_iso["C_committed"], atol=1e-12)
    np.testing.assert_allclose(m_sw["C_all_trans"], m_iso["C_all_trans"], atol=1e-12)
    np.testing.assert_allclose(m_sw["C_all_stored"], m_iso["C_all_stored"], atol=1e-12)


def test_forced_unsettled_gets_zero_committed_capital():
    """Verify forced hold/bad with stable=False or winner!=forced gets C_committed == 0.0 (R2 P1 #2)."""
    s = wp.pack_state(np.zeros((2, wp.N_NODES)), np.full((2, wp.N_EDGES), 5.0), np.tile([[0.9, 0.05, 0.05]], (2, 1)))
    # Row 0: unsettled forced hold; Row 1: stable winner=1 when forced=0 (mismatch)
    m = wp.evaluate_state_metrics(
        s, 24.0, 0.6, forced=0,
        stable=np.array([False, True]), winner=np.array([-1, 1])
    )
    np.testing.assert_array_equal(m["C_committed"], np.array([0.0, 0.0]))
    # Matching stable forced commitment receives positive credit
    m_ok = wp.evaluate_state_metrics(
        s[:1], 24.0, 0.6, forced=0, stable=np.array([True]), winner=np.array([0])
    )
    assert m_ok["C_committed"][0] > 0.1


if __name__ == "__main__":
    test_simplex_and_gate_conservation()
    test_variational_free_energy_monotone()
    test_log_k_exact_sparse_decay()
    test_analytical_capacity_calibration()
    test_permutation_and_conjugation_equivariance()
    test_parent_worlds_non_conjugate_and_panel_b_counterbalanced()
    test_hidden_2hop_initial_indistinguishability()
    test_causal_routing_stability_and_exact_values()
    test_committed_capital_penalizes_unsettled()
    test_t_prep_timestamp_indexing()
    test_independent_dop853_stability_window()
    test_json_bool_roundtrip()
    test_topology_aware_swap_metrics()
    test_forced_unsettled_gets_zero_committed_capital()
    print("All 14 off-panel wave_probing tests PASSED.")
