"""Greedy schedule (longest job first) of the proposed confirmation on 8 worker slots; job hours from the d1215 and
d1233 logs (32 back to 256: 9.4-9.6 h as built, lever +2%; 64 back to 120: 10.1-11.4 h; K = 32 to 512 with race_k32:
3.06-3.25 h; Gate life+controls: about 321 s a seed-arm, counted as 2 workers)."""
import heapq
def make(tier):
    jobs = []
    a32 = {"T1": 6, "T2": 4}[tier]
    jobs += [("A32_asbuilt", 9.6)] * a32 + [("A32_lever", 9.8)] * a32
    jobs += [("D64_lever", 10.7)] * 8
    k32 = 4
    jobs += [("K32_asbuilt", 3.2)] * k32 + [("K32_lever", 3.25)] * k32
    jobs += [("Gate_fresh_both_arms_2w", 16 * 321 / 3600 / 2)] * 2   # 16 seed-arms on 2 workers, as 2 slots
    jobs += [("KC3_keystep", 0.35), ("KC3_keystep64", 0.7), ("KC3_plain", 0.35)]
    return jobs
for tier in ("T1", "T2"):
    jobs = sorted(make(tier), key=lambda j: -j[1])
    slots = [0.0] * 8
    heapq.heapify(slots)
    for name, h in jobs:
        t = heapq.heappop(slots); heapq.heappush(slots, t + h)
    core = sum(h for _, h in jobs)
    pre = 0.25 + 0.25 + 0.2   # smokes, Gate-dev launch guard, static checks
    print(f"{tier}: {len(jobs)} jobs, {core:.0f} core-hours, batch makespan {max(slots):.1f} h, with smokes+guard "
          f"about {max(slots) + pre + 0.5:.1f} h wall (+0.5 h passive wear tables and judging)")
