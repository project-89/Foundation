"""read_floor.py: the floor control of DESIGN 11.257, read once after all six runs. Statistic: the mean of M_skyrmion
over the recorded sweeps from 1,000 to 20,000, per run."""
import json, statistics as st
G = "/Users/parzival/workspace/foundation-runs/research_2026-11-13/g2_floor"
CORPUS = "/Volumes/WOVEN/p89-archive/wayfaring/06_intelligence/coherence_lattice/out/gauge_skyrmion_G2_L12_bg2.0_s42.json"
def read(p):
    d = json.load(open(p))
    h = [r for r in d["history"] if 1000 <= r["sweep"] <= 20000]
    m = [r["M_skyrmion"] for r in h]
    early = {r["sweep"]: (round(r["M_skyrmion"]), r["n_dead_frame"]) for r in d["history"] if r["sweep"] in (100, 300, 600)}
    return {"mean": st.mean(m), "sd": st.stdev(m), "n": len(m), "min": min(m), "max": max(m), "final": d["final_M_skyrmion"],
            "kick": d.get("kick_strength"), "verdict": d.get("verdict"), "diss": d.get("dissipation_sweep"), "early": early}
c = read(CORPUS)
print(f"corpus kicked run, seed 42: mean {c['mean']:.2f} (sd {c['sd']:.2f}, {c['n']} records, {c['min']:.0f} to {c['max']:.0f}), final {c['final']:.4f}")
rows = {}
for seed in (42, 1, 2):
    for arm in ("nokick", "kick"):
        r = read(f"{G}/{arm}/out/gauge_skyrmion_G2_L12_bg2.0_s{seed}.json")
        rows[arm, seed] = r
        print(f"{arm:6s} seed {seed:2d}: kick_strength {r['kick']}, mean {r['mean']:.2f} (sd {r['sd']:.2f}, {r['min']:.0f} to {r['max']:.0f}), "
              f"final {r['final']:.4f}; M and dead bonds at 100/300/600: {r['early']}; dissipation_sweep {r['diss']}")
print(f"my kicked seed-42 run reproduces the corpus's final M: {abs(rows['kick', 42]['final'] - c['final']) < 1e-9} "
      f"(mine {rows['kick', 42]['final']:.6f}, corpus {c['final']:.6f})")
for seed in (42, 1, 2):
    d = rows["kick", seed]["mean"] - rows["nokick", seed]["mean"]
    print(f"seed {seed:2d}: kicked minus no-kick {d:+.2f} (asked within 20: {'yes' if abs(d) <= 20 else 'NO'})")
nk = rows["nokick", 42]["mean"]
print(f"PREDICTION no-kick seed 42 in 330 +- 15: {nk:.2f}: {'HOLDS' if 315 <= nk <= 345 else 'FAILS'}; refuter (below 300): {'yes' if nk < 300 else 'no'}")
print("no-kick means:", ", ".join(f"{rows['nokick', s]['mean']:.1f}" for s in (42, 1, 2)), "| kicked means:", ", ".join(f"{rows['kick', s]['mean']:.1f}" for s in (42, 1, 2)))
