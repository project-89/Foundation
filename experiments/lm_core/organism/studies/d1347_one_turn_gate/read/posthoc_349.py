# Post hoc counts for the read of 11.347/11.348 (DESIGN 11.349). Passive: reads the stored records and reports only.
# Not an instrument of the test; nothing here is a verdict.
import json
R = "/Users/parzival/workspace/foundation-runs/d1347"
SEEDS = (101, 102, 103, 104)
ARMS = (("PT64", "gate_t", "one turn"), ("PM64", "gate_ref", "as built"))
def rec(f, n, part, s):
    return json.load(open(f"{R}/{f}/{n}_R64_W64_{part}_{s}.json"))
def rep(f, n, s, kind):
    return json.load(open(f"{R}/{f}/reports/{n}_life_{s}.{kind}.json"))
print("1. Novelty races, homes born through one, items with nothing accepted, fills and cuts (turn and pacemaker reports)")
tot_cut_lo = 0
for n, f, name in ARMS:
    for s in SEEDS:
        t, p = rep(f, n, s, "turn"), rep(f, n, s, "pm")
        st = p["counters"]["stats"]
        nov, born, none = st.get("novelty_races", 0), st.get("born_novelty", 0), st.get("no_accept", 0)
        cut, fills, held = t["report"]["cut"], t["turn"]["turn_fills"], t["report"]["held"]
        hs = sum(v * t["as_built"][k.split(",")[0]] for k, v in held.items())
        line = (f"   {name} {s}: novelty races {nov}, homes born through one {born}, searches with nothing accepted {none}, "
                f"recruit searches {st.get('searches', 0) - 1930}; cuts {cut}, fills {fills}, held {held} = {hs} steps")
        if n == "PT64":
            line += f"; novelty races = fills + cuts: {nov} = {fills} + {cut}: {nov == fills + cut}; cuts less nothing-accepted items at least {max(cut - none, 0)}"
            tot_cut_lo += max(cut - none, 0)
        print(line)
print(f"   with the option, cuts that must follow an observed item whose race bore a home: at least {tot_cut_lo} of the cuts in the four lives")
print("2. Held steps and their fall, without and with the life's two delays (4,000 steps)")
for s in SEEDS:
    hs = {}
    for n, f, name in ARMS:
        t = rep(f, n, s, "turn")
        hs[n] = sum(v * t["as_built"][k.split(",")[0]] for k, v in t["report"]["held"].items())
    a, b = hs["PT64"], hs["PM64"]
    print(f"   {s}: held steps {a} with the option, {b} as built: falls {100 * (1 - a / b):.1f}%; with the delays {a + 4000} and {b + 4000}: falls {100 * (1 - (a + 4000) / (b + 4000)):.1f}%")
print("3. The controls (frozen A, B; shuffled A, B) and the margins of R2 and R4 (asked at least 0.20)")
for s in SEEDS:
    for n, f, name in ARMS:
        L, C = rec(f, n, "life", s), rec(f, n, "controls", s)
        m2 = L["A_after_A"] - max(C["frozen_A"], C["shuffled_A"])
        m4 = L["B_after_B"] - max(C["frozen_B"], C["shuffled_B"])
        print(f"   {s} {name}: frozen {C['frozen_A']:.3f}, {C['frozen_B']:.3f}; shuffled {C['shuffled_A']:.3f}, {C['shuffled_B']:.3f}; "
              f"R2 margin {m2:.3f}, R4 margin {m4:.3f}; others' mean change at the revision {L['revision']['others_mean_abs_change']:.4f}, worst drop {L['revision']['worst_drop']:.4f}")
