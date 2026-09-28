# Landscape of the joint functional G on modular graphs (theory scratch, 2026-09-28; creditless)

This covers G = −Σ k cos Δφ + Σ U(k), with Kuramoto dynamics at identical ω, the spine bulk CLR, η = 0.5 and r = 6.92.

**`landscape_map.py`** runs 160 random starts on two graphs and classifies the end states. The graphs are two 6-cliques
joined by 2 bridges, and three 4-cliques in a ring. For each end state it records:
- the number of surviving-bond components M;
- whether each module is internally synchronized;
- the frozen inter-module lags;
- the capital;
- the Jacobian spectrum, where near-zero modes count the gauge mode plus the neutral torus directions.

What it found:
- **Global maximum.** About 94% of starts synchronize into one component. This is the capital maximum: 42.65 on the
  two-clique graph and 27.99 on the ring. Only the gauge mode is neutral.
- **Traps.** About 6% end in pruned modular states with lower capital (41.19; 25.1–26.5). These are local maxima.
  - The equilibrium set there is a neutral torus T^(M−1) of relative module phases: the Jacobian has exactly 1 + (M−1)
    near-zero modes.
  - So the joint landscape has learning traps even for abelian S¹ couplings. LT-67's "no traps on S¹" covers only a
    single bond at fixed alignment.
- **Frozen lags.** All exceed arccos(4/r) = 54.7°; the observed range is 98°–178°. Only 10–21% fall in the NPD ≥ 1
  window of 72°–120°, so NPD reads a coordinate on these tori.

**`band_test.py`** sets two synced cliques at a chosen lag with the bridges at small k₀, then evolves them.
- **Prediction:** at small k the bulk drift is ≈ ηk(c/2 − 2/r). So a pruned bridge is stable iff cos(lag) < 4/r.
- **k₀ = 1e−3:** stays pruned at 60° and above, regrows and syncs at 56° and below. The small offset is the lag's drift
  during the decay.
- **k₀ = 1e−2:** the edge moves to 60–70°.
- **Conclusion:** the torus attracts only on the band where every cut satisfies lag > arccos(4/r), with finite-k₀
  drift shifting the edge upward. Outside the band the bridges regrow and the system climbs to the global maximum.

**Next.** Noise lets a lag cross the band edge (a Kramers-type escape to sync). That can be measured with the thermal
theorem (`ThermalJointCoherenceAscent.lean`).
