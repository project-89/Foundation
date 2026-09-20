"""Planted arithmetic/certificate/inverse controls, no saved-state search."""
from fractions import Fraction as F
import unittest
from . import exact_lp as L, diagnostic as D


def solve(rows, rhs, **kwargs):
    a, b = [[F(v) for v in row] for row in rows], [F(v) for v in rhs]
    result = L.solve(a, b, **kwargs)
    if result["status"] == "feasible":
        assert L.check_primal(a, b, result["primal"])
    if result["status"] == "infeasible":
        assert L.check_dual(a, b, result["dual"])
    return result


class Planted(unittest.TestCase):
    def test_box_feasible(self):
        self.assertEqual(solve([[1]], [2])["primal"], [F(0)])

    def test_box_infeasible(self):
        self.assertEqual(solve([[-1], [1]], [-2, 1])["status"], "infeasible")

    def test_negative_rhs_feasible(self):
        self.assertEqual(solve([[-1], [1]], [-1, 2])["primal"], [F(1)])

    def test_coupled_feasible(self):
        self.assertEqual(solve([[-1, -1], [1, 0], [0, 1]], [-3, 2, 2])["status"], "feasible")

    def test_coupled_infeasible(self):
        self.assertEqual(solve([[-1, -1], [1, 0], [0, 1]], [-5, 2, 2])["status"], "infeasible")

    def test_degenerate_equalities(self):
        r = solve([[1, 1], [-1, -1], [1, 0], [-1, 0], [1, 1]], [1, -1, 0, 0, 1])
        self.assertEqual(r["primal"], [F(0), F(1)])

    def test_primal_negative_rejected(self):
        self.assertFalse(L.check_primal([[F(1)]], [F(2)], [F(-1)]))

    def test_primal_violation_rejected(self):
        self.assertFalse(L.check_primal([[F(1)]], [F(2)], [F(3)]))

    def test_dual_negative_rejected(self):
        self.assertFalse(L.check_dual([[F(1)]], [F(1)], [F(-1)]))

    def test_dual_noncontradiction_rejected(self):
        self.assertFalse(L.check_dual([[F(1)]], [F(1)], [F(1)]))

    def test_dual_wrong_normal_rejected(self):
        self.assertFalse(L.check_dual([[F(-1)]], [F(-1)], [F(1)]))

    def test_nonnegative_domain_obstruction(self):
        self.assertEqual(solve([[1]], [-1])["status"], "infeasible")

    def test_pivot_limit_is_unresolved(self):
        self.assertEqual(solve([[-1], [1]], [-1, 2], pivot_limit=0)["status"], "unresolved")

    def test_bit_limit_is_unresolved(self):
        self.assertEqual(solve([[1]], [256], bit_limit=8)["reason"], "rational_bit_limit")

    def test_malformed_lp_rejected(self):
        with self.assertRaises(ValueError):
            L.solve([[F(1)], [F(1), F(2)]], [F(1), F(2)])

    def test_inverse_plateau_and_tie(self):
        table = [F(-1), F(-1), F(0), F(1)]
        self.assertEqual(D.quantize([F(-1), F(-1, 2), F(1, 2), F(2)], table),
                         [-32768, -32768, -32766, -32765])

    def test_strict_target_boundary(self):
        self.assertEqual(D.P.margin(F(17, 32), True), F(1, 32))
        self.assertFalse(D.P.margin(F(17, 32), True) > F(1, 32))
        self.assertFalse(D.P.margin(F(29, 64), False) > F(1, 32))

    def test_real_cutoff_even_identity(self):
        for k in (-32768, -100, 0, 100, 32768):
            z = F(D.P.cutoff(k) - D.P.cutoff(-k), 131072)
            e = F(65536 - D.P.cutoff(k) - D.P.cutoff(-k), 131072)
            for s in (-1, 1):
                self.assertEqual(F(63 * (65536 - D.P.cutoff(-s * k)), 64 * 65536),
                                 D.BASE + D.SCALE * (s * z + e))

    def test_own_intervals_include_weak_and_abstain(self):
        self.assertEqual(D.own_interval(F(1, 2) + F(1, 1024)), (F(1, 2) + F(1, 1024), None))
        self.assertEqual(D.own_interval(F(3, 4)), (F(17, 32), None))
        self.assertEqual(D.own_interval(F(1, 2)), (F(31, 64), F(1, 2)))
        self.assertEqual(D.own_interval(F(31, 64)), (F(31, 64), F(1, 2)))

    def test_outer_and_inner_error_direction(self):
        state = D.A.Memory("base8").bank
        targets = {a: bool(a % 2) for a in range(6)}
        limits = {"z_min": F(-1, 2), "z_max": F(1, 2), "e_min": F(0), "e_max": F(1, 1000)}
        a, b, _, _ = D.system(state, targets, "outer", limits)
        ai, bi, _, _ = D.system(state, targets, "interior", limits)
        self.assertEqual(a, ai)
        self.assertTrue(all(x > y for x, y in zip(b[:6], bi[:6])))
        zero = {**limits, "e_max": F(0)}
        _, bz, _, _ = D.system(state, targets, "outer", zero)
        self.assertEqual(b[1] - bz[1], limits["e_max"])
        self.assertEqual(b[0], bz[0])
