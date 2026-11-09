"""THE READ CERTIFICATE, PER RECALL (post hoc, development, no line). Named run_probe.py so the drivers count it.

The snapshot's own read_cert.py (DESIGN 11.215, H-READ), run unchanged except for two additions made by exact text
replacement before it is executed:
  - it writes to OUT.json, never to RUN.json.cert.json (the run's own certificate file is left as the run wrote it);
  - for every owner recall it also keeps the smallest TOTAL lit power before a filler lights (sum over every lit
    register of P - LIT: the substrate's lateral inhibition on an unlit unit is 8 times it, substrate.py
    lateral_inhibition) and the certificate with that inhibition in place of the winner's alone (budget_total,
    certified_total; reported beside the line's own, never in its place);
  - for every owner recall it also keeps: the winner's smallest power before any filler lights (P_rec) and when; the
    other slots lit at that moment and at the window's end, with their training roles (0 context, 1 filler, 2 target,
    -1 unused) and the units they own; the largest power any other slot reaches before a filler lights; and the recall's
    certificate margin.
The question: are the weak-winner recalls the ones that end (or dip) with a second slot lit, and which slots are they?
usage: run_probe.py SNAP_STUDIES RUN.json OUT.json"""
import os
import sys
import types

HERE = os.path.dirname(os.path.abspath(__file__))
STUDIES, RUN, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
sys.path = [os.path.join(STUDIES, "d1213_law")] + [p for p in sys.path[1:] if os.path.abspath(p or ".") != HERE]
import run_probe as rp  # noqa: E402  (the depth law's probe module, from the snapshot)

assert os.path.dirname(os.path.abspath(rp.__file__)) == os.path.join(STUDIES, "d1213_law"), rp.__file__
src = open(os.path.join(STUDIES, "d1215_homeostasis", "read_cert.py")).read()


def swap(text, old, new):
    assert text.count(old) == 1, old[:60]
    return text.replace(old, new)


src = swap(src, '    with open(run_json + ".cert.json", "w") as f:', '    with open(OUT_PATH, "w") as f:')
src = swap(src,
           "        other_end.append(bool(any(int(s) != w for s in end_lit)))\n",
           "        other_end.append(bool(any(int(s) != w for s in end_lit)))\n"
           "        _i = int(np.argmin(pw[pre, w]))\n"
           "        _at = [int(s) for s in np.flatnonzero(pw[_i] > thr) if int(s) != w]\n"
           "        _end = [int(s) for s in end_lit if int(s) != w]\n"
           "        _oth = np.delete(pw[pre], w, axis=1)\n"
           "        _owns = lambda s_: [[int(u[0]), int(u[1])] for u, o in owner.items() if o == s_]\n"
           "        DETAIL.append({'row': k, 'context': int(x[0]), 'target': int(x[1]), 'winner': w,\n"
           "                       'unit': [int(units[k][0]), int(units[k][1])], 'ok': int(x[4]),\n"
           "                       'P_rec': float(pw[pre, w].min()), 't_min': _i, 'pre_len': int(pre.stop),\n"
           "                       'n_samples': int(len(pw)), 'winner_power_start': float(pw[0, w]),\n"
           "                       'winner_power_end': float(pw[-1, w]),\n"
           "                       'lit_total_min': float(np.min(np.maximum(pw[pre] - thr, 0.0).sum(axis=1))),\n"
           "                       'lit_at_min_other': _at, 'lit_at_min_roles': [int(role.get(s, -1)) for s in _at],\n"
           "                       'end_lit_other': _end, 'end_lit_other_roles': [int(role.get(s, -1)) for s in _end],\n"
           "                       'end_lit_other_owns': [_owns(s) for s in _end],\n"
           "                       'other_max_power_pre': float(_oth.max()) if _oth.size else 0.0,\n"
           "                       'other_max_slot_pre': int(np.argmax(_oth.max(axis=0)) + (np.argmax(_oth.max(axis=0)) >= w)) if _oth.size else -1})\n")
src = swap(src, "    certified = lhs <= budget\n",
           "    certified = lhs <= budget\n"
           "    for _d, _l, _b in zip(DETAIL, lhs, budget):\n"
           "        _d.update(lhs=float(_l), budget=float(_b), certified=bool(_l <= _b), margin=float(_b - _l),\n"
           "                  budget_total=float(RT * 8.0 * _d['lit_total_min']),\n"
           "                  certified_total=bool(_l <= RT * 8.0 * _d['lit_total_min']))\n")
src = swap(src, '           "filler_slots": int(fill.sum()), "seconds": time.time() - t0}',
           '           "filler_slots": int(fill.sum()), "seconds": time.time() - t0, "detail": DETAIL,\n'
           '           "roles": {int(s_): int(r_) for s_, r_ in role.items()}, "owners": [[int(u[0]), int(u[1]), int(o)] for u, o in owner.items()]}')
mod = types.ModuleType("read_cert_detail")
mod.__dict__["OUT_PATH"] = OUT
mod.__dict__["DETAIL"] = []
exec(compile(src, "read_cert_detail", "exec"), mod.__dict__)
o = mod.certify(RUN, STUDIES, rp=rp)
print(o["run"], "owner recalls", o["owner_recalls"], "certified", round(o["share_certified"], 4), "replay identical",
      o["replay_identical"], f"({o['seconds']:.0f}s)")
