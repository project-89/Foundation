"""Read the four shape-probe JSONs (DESIGN 11.218) and set them against the entry's expectations.

Usage: python3 shape_report.py RUN_DIR [SEED ...]
It computes no new measure: every number printed is a field of shape_<seed>.json, a ratio of two fields named in
the entry, or a count of the cases that meet a threshold written in the entry.
"""
import json
import os
import sys

SCALES = ("0.1", "0.03", "0.01", "0.003")


def load(run_dir, seeds):
    return {s: json.load(open(os.path.join(run_dir, f"shape_{s}.json"))) for s in seeds}


def fmt(x, nd=3):
    if x is None:
        return "  n/a"
    if isinstance(x, (int,)):
        return str(x)
    return f"{x:.{nd}f}"


def above(sp):
    return " ".join(str(sp["n_above"][s]) for s in SCALES)


def verdict(name, flags, need):
    met = sum(bool(f) for f in flags)
    print(f"    -> {name}: met on {met} of {len(flags)} (needs {need})  {'HOLDS' if met >= need else 'MISSED'}")


def cases(data):
    for seed, d in data.items():
        for t in d["targets"]:
            yield seed, str(t), d


def keys_report(data):
    print("\nS1 KEYS (per seed)")
    print("  seed  in_use labelled  own   other  top=own inside  one-bond  cross-fam  class p   corr(code)")
    f_own, f_top, f_in, f_one, f_cross, f_p, f_corr = [], [], [], [], [], [], []
    for seed, d in data.items():
        k = d["keys"]
        ct = k["class_test"]
        print(f"  {seed}  {k['in_use']:5d} {k['labelled']:7d}  {fmt(k['own_cue_alignment']['mean'])} {fmt(k['other_cue_alignment_mean'])}"
              f"  {fmt(k['top_cue_is_label_share'])}  {fmt(k['share_inside_cue_span']['mean'])}  {fmt(k['one_bond_share']['mean'])}"
              f"     {fmt(k['cross_family_key_overlap_mean'])}    {fmt(ct['p_two_sided'])}    {fmt(ct['corr_key_overlap_with_code_overlap'])}")
        f_own.append(k["own_cue_alignment"]["mean"] >= 0.85)
        f_top.append(k["top_cue_is_label_share"] >= 0.9)
        f_in.append(k["share_inside_cue_span"]["mean"] >= 0.9)
        f_one.append(k["one_bond_share"]["mean"] >= 0.9)
        f_cross.append(k["cross_family_key_overlap_mean"] < 0.2)
        f_p.append(ct["p_two_sided"] > 0.05)
        f_corr.append(ct["corr_key_overlap_with_code_overlap"] > 0.8)
    verdict("own-cue alignment at least 0.85", f_own, 3)
    verdict("best cue is the home's own for at least 0.9", f_top, 3)
    verdict("at least 0.9 of power in the cue span", f_in, 3)
    verdict("one-bond share at least 0.9", f_one, 3)
    verdict("cross-family overlap below 0.2", f_cross, 3)
    verdict("keys carry no class (p above 0.05)", f_p, 3)
    verdict("key overlap follows code overlap (above 0.8)", f_corr, 3)
    print("  detail: own min / quartiles; class test same, different, codes same, codes different; random level")
    for seed, d in data.items():
        k = d["keys"]
        ct = k["class_test"]
        q = k["own_cue_alignment"]["quartiles"]
        print(f"  {seed}  min {fmt(k['own_cue_alignment']['min'])} q {fmt(q[0])} {fmt(q[1])} {fmt(q[2])} | same {fmt(ct['same'])}"
              f" diff {fmt(ct['different'])} codes {fmt(ct['codes_same'])} {fmt(ct['codes_different'])} null sd {fmt(ct['null_sd'])}"
              f" | random {fmt(k['random_level'])} | cues with a home {k['cues_with_a_home']}")
    print("  family key overlap (per target case): n, mean, min")
    f_fam = []
    for seed, t, d in cases(data):
        fo = d["keys"]["family_key_overlap"][t]
        print(f"  {seed} target {t}: n {fo['n']:3d}  mean {fmt(fo['mean'])}  min {fmt(fo['min'])}")
        f_fam.append(fo["mean"] is not None and fo["mean"] >= 0.8)
    verdict("family overlap at least 0.8", f_fam, 6)
    print("  dimension: trained Gram (pr; directions above 0.1 0.03 0.01 0.003; top shares) and at birth")
    f_two, f_fine, f_pr = [], [], []
    for seed, d in data.items():
        g, b = d["keys"]["gram"], d["keys"]["at_birth"]
        print(f"  {seed} trained pr {fmt(g['pr'], 2)} above {above(g)} top {' '.join(fmt(x) for x in g['fractions'][:4])}"
              f" ... 34th {fmt(g['fractions'][33], 4)} 35th {fmt(g['fractions'][34], 4)}")
        print(f"  {seed} birth   pr {fmt(b['gram']['pr'], 2)} above {above(b['gram'])} top {fmt(b['gram']['fractions'][0])}"
              f" | own cue {fmt(b['own_cue_alignment_mean'])} one-bond {fmt(b['one_bond_share_mean'])}"
              f" trained-vs-birth {fmt(b['overlap_of_trained_key_with_birth_key_mean'])}"
              f" idle unchanged {fmt(b['unchanged_since_birth_not_in_use_share'])}")
        f_two.append(g["n_above"]["0.1"] == 2 and g["n_above"]["0.03"] == 2)
        f_fine.append(30 <= g["n_above"]["0.003"] <= 36)
        f_pr.append(5 <= g["pr"] <= 8)
    verdict("2 directions at scales 0.1 and 0.03", f_two, 3)
    verdict("30 to 36 directions at scale 0.003", f_fine, 3)
    verdict("participation ratio 5 to 8", f_pr, 3)


def answers_report(data):
    print("\nS2 ANSWERS (per seed)")
    print("  seed  answering/in_use  best   second (signed)  inside  rule   top4   above(0.1 0.03 0.01 0.003)  pr    homes per action")
    f_have, f_best, f_in, f_rule, f_top4, f_four = [], [], [], [], [], []
    for seed, d in data.items():
        a = d["answers"]
        g = a["gram"]
        print(f"  {seed}  {a['homes_with_an_answer']:4d}/{a['of_in_use']:<4d}        {fmt(a['best_action_alignment']['mean'])}"
              f"  {fmt(a['second_action_alignment_mean'])} ({fmt(a['second_action_signed_mean'])})  {fmt(a['share_inside_action_span']['mean'])}"
              f"  {fmt(a['best_action_is_the_rule_share'])}  {fmt(g['top4_share'])}  {above(g):>12}  {fmt(g['pr'], 2)}  {a['homes_per_best_action']}")
        f_have.append(a["homes_with_an_answer"] >= 0.95 * a["of_in_use"])
        f_best.append(a["best_action_alignment"]["mean"] >= 0.9)
        f_in.append(a["share_inside_action_span"]["mean"] >= 0.8)
        f_rule.append(a["best_action_is_the_rule_share"] is not None and a["best_action_is_the_rule_share"] >= 0.9)
        f_top4.append(g["top4_share"] >= 0.8)
        f_four.append(g["n_above"]["0.1"] == 4 and g["n_above"]["0.03"] == 4)
    verdict("at least 0.95 of homes in use hold an answer", f_have, 3)
    verdict("best-action alignment at least 0.9", f_best, 3)
    verdict("at least 0.8 of power in the four codes' span", f_in, 3)
    verdict("best action is the rule's for at least 0.9", f_rule, 3)
    verdict("top four directions hold at least 0.8", f_top4, 3)
    verdict("4 directions at scales 0.1 and 0.03", f_four, 3)
    print("  detail: best min, inside min, column norm max / median, one-bond share, in-register bond (in use mean, max; idle max),"
          " second negative share, top shares")
    for seed, d in data.items():
        a = d["answers"]
        print(f"  {seed}  {fmt(a['best_action_alignment']['min'])} {fmt(a['share_inside_action_span']['min'])}"
              f" | {fmt(a['column_norm']['max'], 4)} {fmt(a['column_norm']['median_of_answering'], 4)}"
              f" | {fmt(a['one_bond_share']['mean'])} | {fmt(a['in_register_bond']['in_use_mean'], 4)}"
              f" {fmt(a['in_register_bond']['in_use_max'], 4)} {fmt(a['in_register_bond']['not_in_use_max'], 4)}"
              f" | {fmt(a['second_action_negative_share'])} | {' '.join(fmt(x) for x in a['gram']['fractions'][:6])}")


def match_report(data):
    print("\nS4 MATCH (per target case; anchors: class separator / lookup table)")
    print("  case       family serving | win    sib    stranger | lift (1.02/0.00) | class share half, winners (1.00/0.28)"
          " | pr half (3.0/10.6) above | dist same-class/diff (0.0/1.0) | d2/home cv (0.004/0.036)")
    f_lift, f_look, f_str, f_strshare, f_cls, f_pr, f_three, f_dist, f_cv = [], [], [], [], [], [], [], [], []
    for seed, t, d in cases(data):
        m = d["match"][t]
        tr, cs, sh, sx, dist, sp = m["triple"]["all"], m["class_share"], m["shares"], m["simplex"], m["distance"], m["spectrum_split_half"]
        ratio = dist["same_class_other_home"] / dist["different_class"] if dist["different_class"] else None
        print(f"  {seed} t{t}   {m['family_size']:4d} {m['serving_homes']:6d}  | {fmt(tr['win'])} {fmt(tr['sib_mean'])} {fmt(tr['oth_mean'])}"
              f"   | {fmt(tr['sibling_lift'])}            | {fmt(cs['split_half'])} {fmt(cs['winners_reference'])}"
              f"                     | {fmt(sp['pr'], 2)}  {above(sp):>11}       | {fmt(ratio)}"
              f"                         | {fmt(sx['d2_per_home_cv'])}")
        f_lift.append(tr["sibling_lift"] >= 0.5)
        f_look.append(tr["sibling_lift"] <= 0.25)
        f_str.append(tr["oth_mean"] <= -0.15)
        f_strshare.append(sh["stranger_at_most_-0.15"] >= 0.7)
        f_cls.append(cs["split_half"] >= 0.7 and cs["split_half"] >= cs["winners_reference"] + 0.3)
        f_pr.append(sp["pr"] <= 5)
        f_three.append(sp["n_above"]["0.1"] == 3)
        f_dist.append(ratio is not None and ratio < 0.25)
        f_cv.append(sx["d2_per_home_cv"] <= 0.3)
    verdict("sibling lift at least 0.5", f_lift, 6)
    verdict("(lookup table) sibling lift at most 0.25", f_look, 6)
    verdict("strangers' mean match at most -0.15", f_str, 6)
    verdict("at least 0.7 of stranger pairs at or below -0.15", f_strshare, 6)
    verdict("class share across halves at least 0.7 and 0.3 above the winners' reference", f_cls, 6)
    verdict("participation ratio across halves at most 5", f_pr, 6)
    verdict("3 directions at scale 0.1 across halves", f_three, 6)
    verdict("same-class distance below a quarter of different-class", f_dist, 6)
    verdict("distance per home: spread at most 0.3", f_cv, 6)
    print("  shares of (context, home) pairs: siblings >=0.15 >=0.30 <=-0.15 | strangers <=-0.15 <=-0.30 neutral >=0.15 | pairs")
    for seed, t, d in cases(data):
        sh = d["match"][t]["shares"]
        print(f"  {seed} t{t}   {fmt(sh['sibling_at_least_0.15'])} {fmt(sh['sibling_at_least_0.30'])} {fmt(sh['sibling_at_most_-0.15'])}"
              f" | {fmt(sh['stranger_at_most_-0.15'])} {fmt(sh['stranger_at_most_-0.30'])} {fmt(sh['stranger_neutral'])}"
              f" {fmt(sh['stranger_at_least_0.15'])} | {sh['sibling_pairs']} {sh['stranger_pairs']}")
    print("  the simplex: unit sizes, serving homes by class, d2 per home (six class pairs), mean, within-class d2; distances")
    for seed, t, d in cases(data):
        m = d["match"][t]
        sx, dist = m["simplex"], m["distance"]
        print(f"  {seed} t{t}   units {sx['unit_sizes']} serving {sx['serving_homes_by_class']} | {' '.join(fmt(x, 2) for x in sx['d2_per_home'])}"
              f" | mean {fmt(sx['d2_per_home_mean'], 2)} within {fmt(sx['within_class_d2_mean'], 2)}"
              f" | same home {fmt(dist['same_home'], 2)} same class {fmt(dist['same_class_other_home'], 2)} diff {fmt(dist['different_class'], 2)}")


def fine_report(data):
    print("\nS4 THE FINE SCALE (no expectation; lottery among n equal copies: leading share about 0.58, 0.43, 0.31 at n = 2, 3, 5)")
    print("  case       contexts per serving home | leading share mean, min | repeat sd | home on own class, on other classes")
    for seed, t, d in cases(data):
        m = d["match"][t]
        print(f"  {seed} t{t}   {m['contexts_per_serving_home']} | {fmt(m['win_share_mean'])} {fmt(m['win_share_min'])}"
              f" | {fmt(m['repeat_sd_mean'])} | {fmt(m['home_mean_match_on_own_class'])} {fmt(m['home_mean_match_on_other_classes'])}")
    print("  by unit size: contexts | match win, sib mean, sib max, stranger mean, stranger max | lift | gains win, best sibling, best stranger")
    for seed, t, d in cases(data):
        m = d["match"][t]
        for b in ("1", "2-3", "4", "5+", "all"):
            if b not in m["triple"]:
                continue
            tr, g = m["triple"][b], m["gains"][b]
            print(f"  {seed} t{t} {b:>4}  {tr['n_contexts']:3d} | {fmt(tr.get('win'))} {fmt(tr.get('sib_mean'))} {fmt(tr.get('sib_max'))}"
                  f" {fmt(tr.get('oth_mean'))} {fmt(tr.get('oth_max'))} | {fmt(tr.get('sibling_lift'))} | {fmt(g.get('win'))}"
                  f" {fmt(g.get('sib_best'))} {fmt(g.get('oth_best'))} | in family {fmt(tr.get('winner_in_family'))}"
                  f" right class {fmt(tr.get('winner_right_class'))}")
    print("  spectra per case: plain (pr; above), across halves (pr; above; repeat count; top shares), winners' reference (pr; above)")
    for seed, t, d in cases(data):
        m = d["match"][t]
        p, h, w = m["spectrum"], m["spectrum_split_half"], m["spectrum_winners_reference"]
        print(f"  {seed} t{t}   plain {fmt(p['pr'], 2)} [{above(p)}] | halves {fmt(h['pr'], 2)} [{above(h)}] repeat {h['n_above_noise']}"
              f" top {' '.join(fmt(x) for x in h['fractions'][:6])} | winners {fmt(w['pr'], 2)} [{above(w)}]")
    print("  seed 1402's guess: share of stranger pairs at or above 0.15 above 0.02 on a target of 1402, below 0.02 elsewhere")
    for seed, t, d in cases(data):
        m = d["match"][t]
        print(f"  {seed} t{t}   stranger >= 0.15: {fmt(m['shares']['stranger_at_least_0.15'], 4)}   winner's gain {fmt(m['gains']['all']['win'])}"
              f"  best stranger's gain {fmt(m['gains']['all']['oth_best'])}  stranger max match {fmt(m['triple']['all']['oth_max'])}")


def rows_report(data):
    print("\nS3 ROWS (per target case): stored weight of serving homes on the bells of own / sibling / stranger contexts' homes")
    f_sib, f_str = [], []
    for seed, t, d in cases(data):
        r = d["rows"]["per_target"][t]
        sw, es = r["stored_weight"], r["energy_share_by_source"]
        print(f"  {seed} t{t}   rows {r['family_rows']:3d} | serving own {fmt(sw['serving_own'])} sibling {fmt(sw['serving_sibling'])}"
              f" stranger {fmt(sw['serving_stranger'])} | not serving: sibling {fmt(sw['not_serving_sibling'])}"
              f" stranger {fmt(sw['not_serving_stranger'])}")
        print(f"             power by source: own {fmt(es['own'])} sibling {fmt(es['sibling'])} stranger {fmt(es['stranger'])}"
              f" context copies {fmt(es['context_copy'])} same family {fmt(es['same_target_family'])}"
              f" other family {fmt(es['other_target_family'])} not in use {fmt(es['not_in_use'])}")
        print(f"             power by band: {' '.join(fmt(x) for x in r['energy_share_by_band'])}"
              f" | own by band {' '.join(fmt(x) for x in r['own_by_band'])} | stranger by band {' '.join(fmt(x) for x in r['stranger_by_band'])}")
        f_sib.append(sw["serving_own"] is not None and sw["serving_sibling"] is not None and sw["serving_sibling"] >= 0.5 * sw["serving_own"])
        f_str.append(sw["serving_stranger"] is not None and sw["serving_stranger"] < 0)
    verdict("sibling weight at least half the own weight", f_sib, 6)
    verdict("stranger weight below zero", f_str, 6)
    print("  serving rows (per seed): n, pr, above | cosine same unit, other target same class, same target other class,"
          " other target other class | bands")
    f_same, f_cross, f_diff, f_pr = [], [], [], []
    for seed, d in data.items():
        r = d["rows"]
        s = r["serving_rows"]
        c = s["cosine_by_relation"]
        print(f"  {seed}  n {s['n']:3d} pr {fmt(s['gram']['pr'], 2)} [{above(s['gram'])}] | {fmt(c['same_unit']['mean'])}"
              f" {fmt(c['other_target_same_class']['mean'])} {fmt(c['same_target_other_class']['mean'])}"
              f" {fmt(c['other_target_other_class']['mean'])} | bands {' '.join(fmt(x) for x in r['bands'])}"
              f" | own bells' largest weight {fmt(r['own_bells_largest_weight'], 4)}")
        f_same.append(c["same_unit"]["mean"] is not None and c["same_unit"]["mean"] >= 0.5)
        f_cross.append(c["other_target_same_class"]["mean"] is not None and c["other_target_same_class"]["mean"] >= 0.5)
        f_diff.append(all(c[k]["mean"] is not None and -0.35 <= c[k]["mean"] <= 0.35
                          for k in ("same_target_other_class", "other_target_other_class")))
        f_pr.append(4 <= s["gram"]["pr"] <= 8)
    verdict("same-unit rows: mean cosine at least 0.5", f_same, 3)
    verdict("same class across targets: mean cosine at least 0.5", f_cross, 3)
    verdict("different classes: mean cosine between -0.35 and 0.35 (does not tell the pictures apart)", f_diff, 3)
    verdict("serving rows' participation ratio 4 to 8", f_pr, 3)
    print("  detail: row norms by kind (context, target, not in use), counts; per-target Gram pr")
    for seed, d in data.items():
        r = d["rows"]
        n, c, s = r["row_norm_by_kind"], r["count_by_kind"], r["serving_rows"]
        extra = " ".join(f"{k[-2:]}: pr {fmt(v['pr'], 2)} [{above(v)}]" for k, v in s.items() if k.startswith("gram_target_"))
        print(f"  {seed}  norms {fmt(n['context'])} {fmt(n['target'])} {fmt(n['not_in_use'])} | counts {c['context']} {c['target']}"
              f" {c['idle']} {c['not_in_use']} | {extra}")


def whole_report(data):
    print("\nTHE WHOLE MATCH SPACE, TILINGS AND GROWTH (per seed)")
    print("  correlations across halves: same condition, same context other target, same class (same target, other target),"
          " different class")
    f_same = []
    for seed, d in data.items():
        c = d["match"]["condition_correlation"]
        print(f"  {seed}  {fmt(c['same_condition'])} {fmt(c['same_context_other_target'])} {fmt(c['same_class_other_context_same_target'])}"
              f" {fmt(c['same_class_other_context_other_target'])} {fmt(c['different_class'])}")
        f_same.append(abs(c["same_condition"] - c["same_context_other_target"]) <= 0.1)
    verdict("a context's two conditions sit on one point (within 0.1)", f_same, 3)
    print("  the whole space: plain (pr; above), across halves (pr; above; repeat count; top shares)")
    for seed, d in data.items():
        w = d["match"]["whole"]
        p, h = w["spectrum"], w["spectrum_split_half"]
        print(f"  {seed}  {w['conditions']} x {w['coordinates']} | plain {fmt(p['pr'], 2)} [{above(p)}] | halves {fmt(h['pr'], 2)} [{above(h)}]"
              f" repeat {h['n_above_noise']} top {' '.join(fmt(x) for x in h['fractions'][:8])}")
    print("  tilings: adjusted Rand index of the two targets' splits inside each class; mean; null mean, sd; p")
    f_til = []
    for seed, d in data.items():
        t = d["match"]["tilings"]
        print(f"  {seed}  {' '.join(fmt(x) for x in t['rand_index_within_class'])} | mean {fmt(t['mean'])} | null {fmt(t['null_mean'])}"
              f" sd {fmt(t['null_sd'])} | p {fmt(t['p_at_least'])}")
        f_til.append(t["p_at_least"] > 0.05)
    verdict("the two targets split a class independently (p above 0.05)", f_til, 3)
    print("  labels: slots in use, context / target / idle slots, purity mean and min, main home is an evaluation home,"
          " distinct main homes, family sizes, with a class, memories (JSON)")
    for seed, d in data.items():
        lb = d["labels"]
        print(f"  {seed}  {d['in_use']} | {lb['context_slots']} {lb['target_slots']} {lb['idle_slots']} | {fmt(lb['purity_mean_in_use'])}"
              f" {fmt(lb['purity_min_in_use'])} | {fmt(lb['main_home_is_an_eval_home_share'])} | {lb['distinct_main_homes']}"
              f" | {lb['family_sizes']} {lb['family_with_class']} | {d['memories_per_target_json']}")
    print("  growth, 16 windows: slots in use at each window's end")
    f_ctx, f_tgt = [], []
    for seed, d in data.items():
        g = d["growth"]
        print(f"  {seed}  in use   {' '.join(str(w['in_use_end']) for w in g)}")
        print(f"        context effective homes {' '.join(fmt(w['context_effective_homes'], 2) for w in g)}")
        print(f"        target effective homes  {' '.join(fmt(w['target_effective_homes'], 1) for w in g)}")
        print(f"        target distinct winners {' '.join(fmt(w['target_distinct_winners'], 1) for w in g)}")
        print(f"        target reward           {' '.join(fmt(w['target_reward'], 2) for w in g)}")
        f_ctx.append(1.0 <= g[-1]["context_effective_homes"] <= 1.3)
        mem = max(d["memories_per_target_json"].values())
        f_tgt.append(4 <= g[-1]["target_effective_homes"] <= mem)
    verdict("a context ends with 1.0 to 1.3 effective homes", f_ctx, 3)
    verdict("a target's effective homes between 4 and its memories", f_tgt, 3)


def main(argv):
    run_dir = argv[0]
    seeds = [int(s) for s in argv[1:]] or [1401, 1402, 1403, 1404]
    data = load(run_dir, seeds)
    print(f"shape_report: {len(data)} seeds from {run_dir}")
    keys_report(data)
    answers_report(data)
    match_report(data)
    fine_report(data)
    rows_report(data)
    whole_report(data)


if __name__ == "__main__":
    main(sys.argv[1:])
