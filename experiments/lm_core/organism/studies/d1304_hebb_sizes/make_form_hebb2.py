"""11.304: writes form_hebb2.py from the registered form_hebb.py (11.302) by exact replacements, each asserted to
occur once. The only change: START may also be file:PATH.npz, a stored state (th, Kx, Ky) to start from; the total
that is held is then the stored state's own sum K^2. form_hebb.py itself is not changed. usage: make_form_hebb2.py"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
s = open(os.path.join(HERE, "..", "d1302_hebb_budget", "form_hebb.py")).read()


def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:70])
    s = s.replace(old, new)


rep('"""11.302 (development): form_budget.py (11.295) with two more arms. WRITTEN BY make_form_hebb.py, do not edit.',
    '"""11.304 (development): form_hebb.py (11.302) with one more start. WRITTEN BY make_form_hebb2.py, do not edit.\n'
    'START file:PATH.npz starts from a stored state (phases th, couplings Kx, Ky of a finished run); the total held\n'
    'is the stored state\'s own sum K^2; KINIT still sets the coupling against which weak bonds are counted. Every\n'
    'arm with START random or ordered is form_hebb.py\'s, unchanged (11.304 control S-C1).\n\n'
    '11.302 (development): form_budget.py (11.295) with two more arms. WRITTEN BY make_form_hebb.py, do not edit.')
rep("usage: form_hebb.py ARM START L T ETA KINIT DT STEPS SEED OUT.json\n  ARM static | plain | budget | hebb | hebbfloor;  START random | ordered;",
    "usage: form_hebb2.py ARM START L T ETA KINIT DT STEPS SEED OUT.json\n  ARM static | plain | budget | hebb | hebbfloor;  START random | ordered | file:PATH.npz;")
rep('and start in ("random", "ordered")\n', 'and (start in ("random", "ordered") or start.startswith("file:"))\n')
rep('    th = rng.uniform(0, 2 * np.pi, (L, L)) if start == "random" else 0.01 * rng.standard_normal((L, L))\n',
    '    th = rng.uniform(0, 2 * np.pi, (L, L)) if start == "random" else 0.01 * rng.standard_normal((L, L))\n'
    '    if start.startswith("file:"):\n'
    '        z0 = np.load(start[5:])\n'
    '        th, Kx, Ky = z0["th"].copy(), z0["Kx"].copy(), z0["Ky"].copy()\n'
    '        assert th.shape == (L, L) and Kx.shape == (L, L) and Ky.shape == (L, L)\n'
    '        budget = float((Kx * Kx).sum() + (Ky * Ky).sum())\n')
open(os.path.join(HERE, "form_hebb2.py"), "w").write(s)
print("form_hebb2.py written;", s.count("\n"), "lines")
