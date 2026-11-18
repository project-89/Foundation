"""11.305, static check before registration and at the driver's stage 0 (short; no claim): the form "length" and the
options failure_cut and clear_form do what their notes say, on a real organism of the Gate's size.
usage: check_length.py [PER_CUE [REVISE_TRIALS]]      (defaults 8 and 8)
For each Gate arm an organism is made as the Gate makes it, taught set A for PER_CUE presentations per cue, and then
one cue's rule is changed and that cue is presented REVISE_TRIALS times (the Gate's own revision calls). Every
learning write, every failure and every opening of that short life is looked at from outside. So short a life rarely
cuts a column that is not zero and does not open the gate, so three things are then done to the organism by hand, on
the register with the longest answer (THE PROBES below):
  every write   nothing outside the written units' rows and columns changes; C stays exactly Hermitian.
  form "length" after a write every written unit's mouth column is 0 or kappa (to 1e-12); at least one column was
                raised; the counters answer_lengths, answer_length_raised and answer_length_born moved.
  form "gain"   no column above kappa; the new counters are absent.
  every failure the cut is read off the couplings themselves (the share removed of each column's component along the
                produced action's code). failure_cut None: it is at most 0.5, or 1 in a trial where the gate opened.
                failure_cut 0: no coupling changes at a failure except in a trial where the gate opened.
  every opening clear_form "whole": the opened slot's whole mouth column is zero right after the slow units' step.
                clear_form None: that step itself changes no coupling.
THE PROBES, in this order:
  graded      the register's confidence is set below the protection line and one failure is given to its slow units:
              the cut they set is at most 0.5 (failure_cut None; it is 0.5 times the home's share, which can be 0)
              or exactly 0 (failure_cut 0).
  fallback    with no cut set (_phys_cut None) the failure rule is called for the register's own action: the cut read
              off the couplings is 0.5 (failure_cut None) or nothing changes (failure_cut 0).
  opening     the register's surprise is set above its threshold and one failure is given to its slow units, with
              the split that can take an opening's place switched off: the gate opens; the whole column is zero (clear_form "whole") or no coupling has changed (clear_form None)."""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..", "..", "..")))
from lm_core.organism import gate  # noqa: E402
from lm_core.organism.worlds import make_bandit_world  # noqa: E402


def check(name, cfg, per_cue, revise_trials):
    world = make_bandit_world(101, width=gate.width_of(cfg))
    org = gate.make_organism(cfg, world, 101)
    kappa, form = org.answer_bound, org.answer_bound_form
    fc, clear = cfg.get("failure_cut"), cfg.get("clear_form")
    mouth = org._mouth_units
    seen = dict(writes=0, bad_cols=0, raised=0, max_col=0.0, herm=0.0, outside=0, failures=0, cuts=[], cut_at_zero=0,
                changed_without_cut=0, openings=0, opening_bad=0, opened_now=False)
    write0, weaken0, slow0 = org._write, org.weaken_answer, org._slow_units_step

    def write(register, change):
        units = org.body.register_units(register)
        C0 = org.body.C.copy()
        before = np.linalg.norm(C0[np.ix_(mouth, units)], axis=0)
        write0(register, change)
        C1 = org.body.C
        after = np.linalg.norm(C1[np.ix_(mouth, units)], axis=0)
        keep = np.ones(C1.shape[0], dtype=bool)
        keep[units] = False
        seen["outside"] += int(not np.array_equal(C0[np.ix_(keep, keep)], C1[np.ix_(keep, keep)]))
        seen["writes"] += 1
        seen["max_col"] = max(seen["max_col"], float(after.max()))
        if form == "length":
            seen["bad_cols"] += int(np.sum((after != 0.0) & (np.abs(after - kappa) > 1e-12)))
            seen["raised"] += int(np.sum((before < kappa * (1 - 1e-9)) & (np.abs(after - kappa) <= 1e-12)))
        else:
            seen["bad_cols"] += int(np.sum(after > kappa + 1e-9))
        seen["herm"] = max(seen["herm"], float(np.abs(C1 - C1.conj().T).max()))

    def slow(m, rewarded, cue, mask):
        C0 = org.body.C.copy()
        n0 = org.filing.stats.get("phys_gate_opened", 0)
        out = slow0(m, rewarded, cue, mask)
        if org.filing.stats.get("phys_gate_opened", 0) > n0:
            seen["openings"] += 1
            seen["opened_now"] = True
            col = np.linalg.norm(org.body.C[np.ix_(mouth, org.body.register_units(m))])
            if clear == "whole":
                seen["opening_bad"] += int(col != 0.0)
            else:
                seen["opening_bad"] += int(not np.array_equal(C0, org.body.C))
        return out

    def weaken():
        C0 = org.body.C.copy()
        weaken0()
        C1 = org.body.C
        seen["failures"] += 1
        code = np.exp(1j * np.asarray(org.action_codes[org._produced_action], dtype=float))
        code = code / np.linalg.norm(code)
        hidden = np.arange(org.body.first_hidden, C1.shape[0])
        p0, p1 = np.abs(code.conj() @ C0[np.ix_(mouth, hidden)]), np.abs(code.conj() @ C1[np.ix_(mouth, hidden)])
        had = p0 > 1e-9
        cuts = 1.0 - p1[had] / p0[had]
        cuts = cuts[np.abs(cuts) > 1e-9]
        if np.array_equal(C0, C1):
            seen["cut_at_zero"] += int(np.any(had))
        elif len(cuts) == 0:
            seen["changed_without_cut"] += 1
        for c in cuts:
            seen["cuts"].append((round(float(c), 6), seen["opened_now"]))

    org._write, org.weaken_answer, org._slow_units_step = write, weaken, slow
    rng = np.random.default_rng([101, 7])

    def trial(present_world, cue):
        seen["opened_now"] = False
        noisy, mask = present_world.present(cue, rng, 1)
        return org.learn_from_reward(noisy[0], mask[0], lambda a: present_world.reward(cue, a))

    share = gate.train(org, world, world.cues("A"), per_cue, rng)
    c_star, new_action = gate._revision_draw(world, 101)
    revised = world.revise(c_star, new_action)
    right = sum(int(trial(revised, c_star)[1]) for _ in range(revise_trials))
    st = org.filing.stats
    natural = dict(failures=seen["failures"], cuts=sorted({c for c, _ in seen["cuts"]}), openings=seen["openings"])
    ok = (seen["writes"] > 0 and seen["bad_cols"] == 0 and seen["herm"] == 0.0 and seen["outside"] == 0
          and seen["changed_without_cut"] == 0 and seen["opening_bad"] == 0)
    if fc is None:
        ok = ok and all(c <= 0.5 + 1e-6 or (opened and abs(c - 1.0) < 1e-6) for c, opened in seen["cuts"])
    else:
        ok = ok and all(opened for _, opened in seen["cuts"])
    # THE PROBES
    hidden_regs = [m for m in range(org.body.registers)]
    norms = [float(np.linalg.norm(org.body.C[np.ix_(mouth, org.body.register_units(m))])) for m in hidden_regs]
    m = int(np.argmax(norms))
    A = org.body.C[np.ix_(mouth, org.body.register_units(m))]
    scores = [float(np.linalg.norm((np.exp(1j * np.asarray(c, dtype=float)) / np.sqrt(len(mouth))).conj() @ A)) for c in org.action_codes]
    own_action = int(np.argmax(scores))
    noisy, mask = world.present(world.cues("A")[0], rng, 1)
    probes = {}
    org.filing.confidence[m], org.filing.surprise[m] = 0.1, 0.0
    org._phys_cut = None
    slow(m, False, noisy[0], mask[0])
    g = org._phys_cut
    probes["graded"] = (g is not None) and ((g == 0.0) if fc == 0.0 else (0.0 <= g <= 0.5))
    org._phys_cut, org.current_register, org.last_search_accepted, org._produced_action = None, m, True, own_action
    org._gate_opened = False
    seen["cuts"], seen["opened_now"] = [], False
    C0 = org.body.C.copy()
    weaken()
    got = sorted({c for c, _ in seen["cuts"]})
    probes["fallback"] = np.array_equal(C0, org.body.C) if fc == 0.0 else (len(got) > 0 and all(abs(c - 0.5) < 1e-6 for c in got))
    org.filing.confidence[m], org.filing.surprise[m] = 0.95, 5.0
    org._should_split = lambda _m: False        # the probe is of the opening, not of the split that can take its place
    n_open, C0 = seen["openings"], org.body.C.copy()
    slow(m, False, noisy[0], mask[0])
    col = float(np.linalg.norm(org.body.C[np.ix_(mouth, org.body.register_units(m))]))
    probes["opening"] = (seen["openings"] == n_open + 1 and org._phys_cut == 1.0 and seen["opening_bad"] == 0
                         and ((col == 0.0 and norms[m] > 0.0) if clear == "whole" else np.array_equal(C0, org.body.C)))
    ok = ok and all(probes.values())
    if form == "length":
        ok = ok and seen["raised"] > 0 and all(st.get(k, 0) > 0 for k in ("answer_lengths", "answer_length_raised", "answer_length_born"))
    else:
        ok = ok and not any(k in st for k in ("answer_lengths", "answer_length_raised", "answer_length_born"))
    ok = ok and (("answers_cleared_whole" in st) == (clear == "whole"))
    print(f"{name:13s} {'HOLDS' if ok else 'FAILS'}: writes {seen['writes']}, off the rule {seen['bad_cols']}, changed outside the written units "
          f"{seen['outside']}, |C - C^H| {seen['herm']:.0e}, largest column {seen['max_col']:.4f}, raised {seen['raised']}; failures {natural['failures']}, "
          f"cuts read off {natural['cuts'][:6]}, openings {natural['openings']}; probes graded {probes['graded']} (cut set {g}), fallback "
          f"{probes['fallback']} (read off {got}), opening {probes['opening']}; counters {st.get('answer_lengths')}/{st.get('answer_length_raised')}/"
          f"{st.get('answer_length_born')}/{st.get('answers_cleared_whole')}; rewarded {share:.3f} in training, {right} of {revise_trials} after the change")
    return ok


def main():
    per_cue = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    revise_trials = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    arms = json.load(open(os.path.join(HERE, "gate_configs.json")))
    oks = [check(name, cfg, per_cue, revise_trials) for name, cfg in arms.items()]
    print("check_length:", "ALL HOLD" if all(oks) else "A CHECK FAILS")


if __name__ == "__main__":
    main()
