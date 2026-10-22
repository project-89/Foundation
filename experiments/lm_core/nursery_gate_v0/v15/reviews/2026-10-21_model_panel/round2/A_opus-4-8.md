Write is disabled in this read-only review session, and the task itself forbids creating files — so I'll deliver the review directly. Every canon fact below is cited from files I read.

---

# Reviewer A (design): the first self-moving experiment

## Stress-test of round 1's five convergent proposals

**1. Close the sensorimotor loop in the trajectory (6/6) — supported, with a correction.** Direct P↔L couplings are *structurally forbidden*: `v05/organism.py:185-186` zeroes `mask[P,L]` and `mask[L,P]`. So the panel's "add Hermitian C[L,P]" (opus-4-5, 4-6) is **illegal in this body**. The canon-legal form is a *drive relay* — re-enter L's settled phases onto P as a transient drive. That is the re-entrant beat (`v15/DESIGN.md` §8.6, d172), which already chained at **0.964** offline (DI_KW_V4, line 1038) and is in Lean (`StoreIndexRead.lean`: `reentrantRead_of_hop`, `reentrantRead_eq_indexRead_of_noHop`). It is **not yet in the living organism** FEMSG — it is phase-2 item #2 (DESIGN line 5201).

**2. A slow variable that lets settled states go (both Fables) — supported, un-tried.** No adaptation term exists; the only cross-time carrier today is accidental sensory ringing (§11.35, incumbency 1.33). This is what turns the beat from a scheduled hop into a self-moving event.

**3. Error/reward as local temperature (5/6) — correspondence exists, unrealized.** `EvidenceGatedRevision.lean` `barrier_gate_correspondence` proves a barrier `B ≥ T·log(A·H/α)` gives the CUSUM gate's α-budget — but the file states the substrate is **not shown to realize the barrier** (lines 41-42). Premature for a first experiment.

**4. Softer WTA / lower λ (6/6) — contradicted by canon.** The filing switch is *derived*: **λ\*=4** (§11.20, lines 3652-3659). At λ=1, read leak is 0.56 and formed-key routing collapses to 0.32. Lowering λ to ~1.5 would break R1-R4 that currently pass. **Do not touch λ.**

**5. Composition as phase multiplication / cubic three-wave (4/6, for G2) — already tried, negative.** `GaugeRooting.lean` proves pairwise bond phasors *sum, never multiply* variable phases (`no_substrate_bond_phasor_product`). v0.6's triadic organ T *is* that cubic term — L driven by `wP[IU]*wP[JU]` (`w1/organism_w1.py:57-60`) — and its held-out G2 is **at chance, 0.27**, "does not generalize under reward" (`w1/ERRATA.md` §3). **Defer G2** (matches DESIGN phase-2 #5, line 5206).

**Conclusion:** proposals 1 and 2 are the live, canon-supported, un-built pair; 4 and 5 are refuted; 3 is premature.

## The experiment: physical re-entrant beat driven by register adaptation

Make chaining happen inside one continuous trajectory — no harness hop, no theta decision — by adding two substrate-legal pieces to FEMSG and testing R6 on the reward-only Gate.

**Why first.** It is the lead's goal verbatim: "the first piece of computation carried through the organism's own trajectory" (§11.39, line 5202). It targets the cleanest hard failure — R6 direct **1/8** (hop 0.61-0.98; line 5163) — the mechanism already reaches 0.96 and is in Lean, and it leaves R1-R4 physics untouched.

**Mechanism (precise).** Today chaining is a harness hop: `test_minimal_scaffold.py:224` takes `np.angle(w[0,L])` from a finished settle and calls a *fresh* `sc.present` on P. Replace with two edits to the organism's own settle in `physical_filing.py` (the langevin `drive[:,P]` clamp path from `v05/organism.py:142`):

- **(a) Output→sensory relay (drive, not coupling).** After the first settle window, add `drive[:,P] += relay_gain·exp(i·angle(w[:,L]))` for a second window of the *same* trajectory (no reset, no re-noise). Legal — a `drive_i` term, so `mask[P,L]` stays zero. This is `reentrantRead` beat-2 made physical and continuous.
- **(b) Per-register adaptation (slow variable).** Add `a_i` with `da_i/dt=(|w_i|²−a_i)/τ_a`, effective `μ_i→μ_i−κ·a_i`, on the 32 H units. The x-register fatigues after driving L to o; with the relay placing o on P, inhibition hands the race to o's register → L shows a(o). Chaining becomes latching, not a call.
- **(c) Exact EP via learning windows (§11.15).** Adaptation + relay break detailed balance, so EP's contrast is valid only at equilibrium (lines 3385-3392). Resolve as the canon prescribes: **freeze `a_i` and disable the relay during EP answer-writes** (the write runs in the ω=0 gradient-flow regime where EP is exact, line 3383); run adaptation + relay only during inference/read. This is Michael's near-equilibrium window.

**Design window from canon, not tuning.** For the rival to win, adaptation must cut the incumbent's effective drive by `>1/1.33≈25%` (incumbency 1.33, §11.35): set `κ·a_sat≈0.3·κ_eff`, `τ_a≈2` settle-times. Keep λ=4 and encoding-mode routing (§11.20, §11.28): route with L↔H feedback *off*, then run the relay beat with full couplings — the canon's encode/recall split (line 4055), which also explains why "keep L↔H on during routing" (opus-4-7) is wrong.

**Test.** `gate_life.py --parts chain,life,controls --teach bandit --seeds 189-196`, arm FEMSG-RA vs baseline FEMSG. R6 scored as coded (`test_minimal_scaffold.py:211-226`; `chain ≥ 0.50 and chain − max(a_only,b_only) ≥ 0.15`, gate_life line 297). Controls-before-claims: frozen/shuffled organisms and A-only/B-only arms already exist; require R1-R4 unchanged within ±1 seed.

**Predictions.**
- R6 **direct** ≥ 0.50 and ≥ 0.15 over max(A-only, B-only) on ≥ 6/8 fresh seeds (hop ceiling 0.61-0.98; offline beat 0.96).
- Two decode plateaus in the logged H/L trajectory: first → x's register, second → a(o) on L; first-plateau dwell scales with τ_a.
- R1-R4 within ±1 seed of FEMSG (8/8, 8/8, 8/8, 6/8; line 5161); leak unchanged (λ=4 untouched).

**Falsifiers.**
- State never leaves the first plateau at any κ below where R2 drops under 8/8 → adaptation can't drive itinerancy here; fall back to the *proven* theta-gated d172 beat as a discrete (still trajectory-internal) event.
- Second plateau decodes at chance (0.25) across seeds → the relay decoheres under feedback; the hop is irreducible.
- Freezing `a_i` for writes still regresses R2/R4 → window separation insufficient; residual-current EP bias (§11.15) is real and needs the non-equilibrium estimator, not this experiment.

## Canon ledger
**Supports:** re-entrant beat 0.964 (§8.6/d172); `StoreIndexRead.lean`; relay-as-drive legality (`v05:185`); learning windows reconcile adaptation with exact EP (§11.15); incumbency 1.33 fixes κ (§11.35); encode/recall split (§11.28). **Contradicts the panel:** C[L,P] coupling illegal (mask); lowering λ breaks the derived λ\*=4 switch (§11.20); "L↔H on while routing" opposes the encoding-mode result; the cubic/G2 leap already failed at chance in v0.6's T (`w1/ERRATA.md` §3).

---

Note: this is a read-only review; I verified every fact directly with Read/Grep/Glob and spawned no sub-agents (per standing cost guidance), and made no edits — the deliverable is this text, since Write is disabled and the task forbids creating files. (~1,080 words.)
