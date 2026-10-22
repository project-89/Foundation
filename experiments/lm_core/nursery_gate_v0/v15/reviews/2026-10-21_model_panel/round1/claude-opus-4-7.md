# Review

**1. The missing principle.** The organism is already Hermitian; it should be *reentrant*. Treat the whole (P, H, L) state as a single continuous trajectory on one manifold whose limit-cycle attractors are the memories. Perception, action, and recall are the same dynamics seen through different projections; there is no privileged "settle then read" moment. Memory is a basin shape on that manifold — a Chladni mode across P–H–L together — not a thing stored *at* a register. The project lead's intuition says this; the implementation does not honour it.

**2. Why the current design structurally falls short.**

The design is three slot-machine commitments wearing physics clothing:

- **Registers as labeled slots.** The 16 bistable registers factor "which memory" from "what it says," so revision becomes "overwrite a slot," which collides with protection. **→ R5 fails** (1/8): protect-or-rewrite is a binary where a basin would be a continuous *deformation*.
- **Keys-plus-answers.** C[H,P] identifies, C[L,H] responds. There is no code in H that reflects task structure — only cue identity. **→ G2 anti-generalizes** (0/8, below chance): the organism answers novel combinations by nearest filed neighbour, exactly what per-cue filing predicts.
- **Encoding mode breaks the loop.** Cutting L↔H during routing severs the one path by which output could re-drive input. **→ R6 fails** (1/8 without the harness hop): nothing in physics carries o(x) back onto P, so x → a(o(x)) is literally not a dynamical path.
- **Harness as crutch.** CUSUM, maturity counts, merge, evict exist because the physics has no gradient for *when* to deform a basin. **→ R4** (6/8) is an interference problem that would be absent if writes were pressure-modulated rather than slot-gated.

R1–R3 pass because they only exercise the slot-machine's good side: identify, store, keep.

**3. A concrete mechanism in this substrate.**

Three edits, each physical:

(a) **Keep L↔H couplings on during the routing race.** Hermitian symmetry already provides the backward path; encoding-mode disables it for no principled reason. State is always joint; a cue x pulls L toward a(x) *and* pulls P toward whatever L was previously settled on.

(b) **Replace per-register EP with trajectory-wide contrastive Hebbian, globally on C, gated by *integrated* reward prediction error over the last few hundred steps.** No routing of writes to a register; the whole coupling matrix absorbs the contrast. A memory becomes a distributed mode, so collisions are smeared rather than catastrophic — and revision is deformation of the same mode, not overwrite of a slot.

(c) **Factor H.** Instead of 16 registers × 2, use *two* rings of 8 oscillators with cross-ring inhibition that selects one phase on each ring at steady state. The hidden code is now a product space. G2's "f1 + f2 mod 4" becomes a linear read-off on H, because the factors are explicit in H's geometry. Growth = adding another ring.

Together these make the organism one continuous resonator whose limit cycles chain by construction: a settled (x, h\*, a) relaxes into (o(x), h\*\*, a(o(x))) if those pairs were co-trained, because L drives P through C.

**4. First experiment, prediction, falsifier.**

Smallest edit: just do (a) — keep L↔H on during routing. Rerun R6 with no harness hop.

- **Prediction:** chaining ≥ 0.6 on ≥ 4 of 8 seeds; R1–R4 unchanged within ±1 seed; R5 unchanged (not addressed).
- **Falsifier:** chaining stays at phase-A'-only levels across all 8 seeds. That would mean the forward path is not weak but *absent* — the real missing piece is on the write side (b) or (c), and inference-loop closure alone cannot buy chaining.

If (a) fails but (a)+(b) succeeds on R6 and R5, that locates the problem in the gating of writes. If G2 only moves under (c), that confirms factor-structure is independent of loop closure.

**5. One leap, probably wrong.**

Reward should not gate writes at all. Writes should happen continuously at a low rate on *every* trajectory, and reward should modulate only the **local temperature of C**: correct trajectories cool and crystallize their modes, incorrect trajectories stay hot and anneal. Protection, maturity counts, CUSUM, merge, evict all evaporate — a mature memory is just a cold basin; revision is a local reheat triggered by sustained error; forgetting is slow residual annealing in regions no trajectory revisits. The harness becomes almost nothing. Probably wrong because global temperature control is hard to make local and stable, but if it works it collapses six harness mechanisms into one physical knob.

**Where I disagree with the framing.** "Reward-only, 96 presentations per cue" is treated as a constraint of the problem; it is really a cause of several of the failures and should be relaxed on principle. A scalar reward cannot teach a factor code (G2) or the correct direction of a basin deformation (R5) in a sample budget this small. A weak self-supervised pressure — L predicts the next P snapshot through the same C — is still pure physics (it is just closing the Hermitian loop in time), costs no extra labels, and I would expect it to help R6 and G2 more than any of the three edits above. The brief frames this as "learn from consequences"; consequences are not the only teaching signal physics affords you, and insisting that they are is part of what forces the slot-machine architecture.
