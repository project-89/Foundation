"""11.296: writes form_cost.py from the registered form_budget.py (11.295) by exact replacements, each asserted to
occur once, so that the only differences are the ones listed here. form_budget.py itself is not changed.
usage: make_form_cost.py"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
s = open(os.path.join(HERE, "..", "d1295_budget", "form_budget.py")).read()


def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:70])
    s = s.replace(old, new)


rep('"""11.295 (development): THE PRICE OF COUPLING AS A STATE, NOT A CONSTANT.',
    '"""11.296 (development): form_budget.py (11.295) with one more arm, cost. WRITTEN BY make_form_cost.py, do not edit.\n'
    'Cost rule:  dK/dt = eta (R0(K) cos dtheta - 2 mu(t) K),  mu(t) = sum K cos dtheta / (2 sum K^2 / R0(K)),\n'
    'so that the total cost sum W(K), W\'(K) = 2 K / R0(K), does not change (Lean: BudgetRule.cost_budget_joint_descent).\n'
    'W is tabulated on form2d\'s own grid from form2d\'s own R0 table; after each Euler step the couplings are rescaled by\n'
    'one common factor (one Newton step) to hold sum W. For the cost arm the stored lam is mu, budget is sum W at the\n'
    'start and budget_ratio is sum W over it; sum_sq_ratio (every arm) is sum K^2 over its start.\n'
    'The static, plain and budget arms are form_budget.py\'s, unchanged (11.296 controls K-C1, K-C2).\n\n'
    '11.295 (development): THE PRICE OF COUPLING AS A STATE, NOT A CONSTANT.')
rep("usage: form_budget.py ARM START L T ETA KINIT DT STEPS SEED OUT.json\n  ARM static | plain | budget;",
    "usage: form_cost.py ARM START L T ETA KINIT DT STEPS SEED OUT.json\n  ARM static | plain | budget | cost;")
rep("from form2d import DEAD, R0, R_RULE, SAMP, k_uniform, windings  # noqa: E402\n",
    "from form2d import DEAD, R0, R_RULE, SAMP, _GRID, _TAB, k_uniform, windings  # noqa: E402\n\n"
    "_WP = np.concatenate([[4.0], 2.0 * _GRID[1:] / _TAB[1:]])                      # W'(K) = 2 K / R0(K), W'(0) = 4\n"
    "_WT = np.concatenate([[0.0], np.cumsum(0.5 * (_WP[1:] + _WP[:-1]) * np.diff(_GRID))])\n"
    "_KTOP, _RTOP = float(_GRID[-1]), float(_TAB[-1])\n\n\n"
    "def W(K):\n"
    "    \"\"\"The cost with the price taken off, W(K) = integral of 2 s / R0(s) from 0 to K (beyond the table: R0 held).\"\"\"\n"
    "    return np.interp(np.minimum(K, _KTOP), _GRID, _WT) + (np.maximum(K, _KTOP) ** 2 - _KTOP ** 2) / _RTOP\n\n\n"
    "def ksq_over_r0(K):\n"
    "    return np.where(K > 1e-12, K * K / np.maximum(R0(K), 1e-300), 0.0)\n\n\n"
    "def total(arm, Kx, Ky):\n"
    "    if arm == \"cost\":\n"
    "        return float(W(Kx).sum() + W(Ky).sum())\n"
    "    return float((Kx * Kx).sum() + (Ky * Ky).sum())\n")
rep('assert arm in ("static", "plain", "budget") and start', 'assert arm in ("static", "plain", "budget", "cost") and start')
rep("    budget = float((Kx * Kx).sum() + (Ky * Ky).sum())\n",
    "    budget = total(arm, Kx, Ky)\n    sq0 = float((Kx * Kx).sum() + (Ky * Ky).sum())\n")
rep("            tot = float((Kx * Kx).sum() + (Ky * Ky).sum())\n", "            tot = total(arm, Kx, Ky)\n")
rep("lam=lam if lam == lam else None, budget_ratio=tot / budget))",
    "lam=lam if lam == lam else None, budget_ratio=tot / budget,\n"
    "                                sum_sq_ratio=float((Kx * Kx).sum() + (Ky * Ky).sum()) / sq0))")
rep('("lam", lam if arm == "budget" and step > 0 else 0.0)', '("lam", lam if arm in ("budget", "cost") and step > 0 else 0.0)')
rep("            Kx, Ky = Kx * fix, Ky * fix\n",
    "            Kx, Ky = Kx * fix, Ky * fix\n"
    "        elif arm == \"cost\":\n"
    "            cx, cy = np.cos(dx), np.cos(dy)\n"
    "            lam = float(((Kx * cx).sum() + (Ky * cy).sum()) / (2.0 * (ksq_over_r0(Kx).sum() + ksq_over_r0(Ky).sum())))\n"
    "            lam_nonpos += lam <= 0.0\n"
    "            Kx = np.clip(Kx + dt * eta * (R0(Kx) * cx - 2.0 * lam * Kx), 0.0, 100.0)\n"
    "            Ky = np.clip(Ky + dt * eta * (R0(Ky) * cy - 2.0 * lam * Ky), 0.0, 100.0)\n"
    "            fix = 1.0 - (total(arm, Kx, Ky) - budget) / (2.0 * (ksq_over_r0(Kx).sum() + ksq_over_r0(Ky).sum()))\n"
    "            worst_fix = max(worst_fix, abs(fix - 1.0))\n"
    "            Kx, Ky = Kx * fix, Ky * fix\n")
rep('spread=m["spread"], lam=m["lam"] if arm == "budget" else None,', 'spread=m["spread"], lam=m["lam"] if arm in ("budget", "cost") else None,')
rep('r_read=(1.0 / m["lam"]) if arm == "budget" and m["lam"] > 0 else None),',
    'r_read=(1.0 / m["lam"]) if arm in ("budget", "cost") and m["lam"] > 0 else None),')
open(os.path.join(HERE, "form_cost.py"), "w").write(s)
print("form_cost.py written;", s.count("\n"), "lines")
