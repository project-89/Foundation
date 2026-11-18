"""11.302: writes form_hebb.py from the registered form_budget.py (11.295) by exact replacements, each asserted to
occur once, so that the only differences are the ones listed here. form_budget.py itself is not changed.
usage: make_form_hebb.py"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
s = open(os.path.join(HERE, "..", "d1295_budget", "form_budget.py")).read()


def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:70])
    s = s.replace(old, new)


rep('"""11.295 (development): THE PRICE OF COUPLING AS A STATE, NOT A CONSTANT.',
    '"""11.302 (development): form_budget.py (11.295) with two more arms. WRITTEN BY make_form_hebb.py, do not edit.\n'
    'Hebbian budget rule (arm hebb):  dK/dt = eta (cos dtheta - 2 lam(t) K),  lam(t) = sum K cos dtheta / (2 sum K^2),\n'
    'so that sum K^2 does not change. It is the budget rule with the Bessel factor R0(K) taken off the write: Oja\'s rule\n'
    'on the bond couplings (Lean: BudgetRule.hebbian_sq_budget_joint_descent). No floor and no cap: a coupling may pass\n'
    'through zero. Arm hebbfloor is the same rule with the couplings clipped to [0, 100] before the common rescale, as\n'
    'the budget arm clips them. After each Euler step the couplings are rescaled by one common factor to hold sum K^2.\n'
    'Stored beside form_budget.py\'s numbers, for every arm: weak_frac (share of bonds below half the starting coupling),\n'
    'neg_frac (share below zero), spread_all (standard deviation of all couplings over the starting coupling).\n'
    'dead_frac keeps form2d\'s meaning (K < 1e-6), so it counts negative couplings as dead; the winding counter reads\n'
    'raw phase differences and is not corrected for negative couplings.\n'
    'The static, plain and budget arms are form_budget.py\'s, unchanged (11.302 control H-C1).\n\n'
    '11.295 (development): THE PRICE OF COUPLING AS A STATE, NOT A CONSTANT.')
rep("usage: form_budget.py ARM START L T ETA KINIT DT STEPS SEED OUT.json\n  ARM static | plain | budget;",
    "usage: form_hebb.py ARM START L T ETA KINIT DT STEPS SEED OUT.json\n  ARM static | plain | budget | hebb | hebbfloor;")
rep('assert arm in ("static", "plain", "budget") and start',
    'assert arm in ("static", "plain", "budget", "hebb", "hebbfloor") and start')
rep("ex=0.0, ey=0.0, jx=0.0, jy=0.0, jx2=0.0, jy2=0.0, spread=0.0, lam=0.0)\n"
    "    last_q = dict(n=0, v_live=0.0, v_dead=0.0, dead=0.0)\n",
    "ex=0.0, ey=0.0, jx=0.0, jy=0.0, jx2=0.0, jy2=0.0, spread=0.0, lam=0.0,\n"
    "               weak=0.0, neg=0.0, spread_all=0.0)\n"
    "    last_q = dict(n=0, v_live=0.0, v_dead=0.0, dead=0.0, weak=0.0, neg=0.0, spread_all=0.0)\n")
rep("            tot = float((Kx * Kx).sum() + (Ky * Ky).sum())\n",
    "            tot = float((Kx * Kx).sum() + (Ky * Ky).sum())\n"
    "            allk = np.concatenate([Kx.ravel(), Ky.ravel()])\n"
    "            weak, neg = float(np.mean(allk < 0.5 * k0)), float(np.mean(allk < 0.0))\n"
    "            spread_all = float(allk.std() / k0)\n")
rep("lam=lam if lam == lam else None, budget_ratio=tot / budget))",
    "lam=lam if lam == lam else None, budget_ratio=tot / budget,\n"
    "                                weak_frac=weak, neg_frac=neg, spread_all=spread_all))")
rep('("lam", lam if arm == "budget" and step > 0 else 0.0)):',
    '("lam", lam if arm in LEARNS_BUDGET and step > 0 else 0.0),\n'
    '                             ("weak", weak), ("neg", neg), ("spread_all", spread_all)):')
rep('                    last_q["dead"] += n_dead / (2 * N)\n',
    '                    last_q["dead"] += n_dead / (2 * N)\n'
    '                    last_q["weak"] += weak\n'
    '                    last_q["neg"] += neg\n'
    '                    last_q["spread_all"] += spread_all\n')
rep("            Kx, Ky = Kx * fix, Ky * fix\n",
    "            Kx, Ky = Kx * fix, Ky * fix\n"
    "        elif arm in (\"hebb\", \"hebbfloor\"):\n"
    "            gx, gy = np.cos(dx), np.cos(dy)\n"
    "            lam = float(((gx * Kx).sum() + (gy * Ky).sum()) / (2.0 * ((Kx * Kx).sum() + (Ky * Ky).sum())))\n"
    "            lam_nonpos += lam <= 0.0\n"
    "            Kx, Ky = Kx + dt * eta * (gx - 2.0 * lam * Kx), Ky + dt * eta * (gy - 2.0 * lam * Ky)\n"
    "            if arm == \"hebbfloor\":\n"
    "                Kx, Ky = np.clip(Kx, 0.0, 100.0), np.clip(Ky, 0.0, 100.0)\n"
    "            fix = float(np.sqrt(budget / ((Kx * Kx).sum() + (Ky * Ky).sum())))\n"
    "            worst_fix = max(worst_fix, abs(fix - 1.0))\n"
    "            Kx, Ky = Kx * fix, Ky * fix\n")
rep('spread=m["spread"], lam=m["lam"] if arm == "budget" else None,',
    'spread=m["spread"], lam=m["lam"] if arm in LEARNS_BUDGET else None,\n'
    '                         weak_frac=m["weak"], neg_frac=m["neg"], spread_all=m["spread_all"],')
rep('r_read=(1.0 / m["lam"]) if arm == "budget" and m["lam"] > 0 else None),',
    'r_read=(1.0 / m["lam"]) if arm in LEARNS_BUDGET and m["lam"] > 0 else None),')
rep('                                 dead_frac=last_q["dead"] / q),',
    '                                 dead_frac=last_q["dead"] / q, weak_frac=last_q["weak"] / q,\n'
    '                                 neg_frac=last_q["neg"] / q, spread_all=last_q["spread_all"] / q),')
rep("\n\ndef main():\n", '\nLEARNS_BUDGET = ("budget", "hebb", "hebbfloor")\n\n\ndef main():\n')
open(os.path.join(HERE, "form_hebb.py"), "w").write(s)
print("form_hebb.py written;", s.count("\n"), "lines")
