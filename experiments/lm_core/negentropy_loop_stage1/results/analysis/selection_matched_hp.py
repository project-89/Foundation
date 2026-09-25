#!/usr/bin/env python3
"""POST-HOC, read-only: matched-hyperparameter A1_onebody / A1_replica / B_precise comparison from the
frozen run's own selection table (VAL, learner seed 1000), via thermo_extract.json."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
X = json.load(open(os.path.join(HERE, 'thermo_extract.json')))
for task in ('T1', 'T2', 'T3'):
    sel = X['selection'][task]
    one = {r['cand_idx']: r for r in sel['A1_onebody']}; rep = {r['cand_idx']: r for r in sel['A1_replica']}; B = {r['cand_idx']: r for r in sel['B_precise']}
    print('==', task, '(val score: T1 val; T2 mean of 4 eval points; T3 in-distribution val)')
    print('cand | hp | one val | rep val | B val | Q_one | Q_rep | Q_B | Q_rep/Q_one | per-chain Q_rep/Q_one | Q_B/Q_rep')
    for c in sorted(one):
        o, r, b = one[c], rep[c], B[c]
        print(f"{c} | eta {o['hp']['eta']} lam {o['hp']['lam']} nh {o['hp']['n_hid']} init {o['hp']['init_scale']} | {o['val']:.3f}{'*' if o['selected'] else ''} | {r['val']:.3f}{'*' if r['selected'] else ''} | {b['val']:.3f}{'*' if b['selected'] else ''} | {o['Q']:.3g} | {r['Q']:.3g} | {b['Q']:.3g} | {r['Q']/o['Q']:.1f} | {r['Q']/64/o['Q']:.3f} | {b['Q']/r['Q']:.1f}")
