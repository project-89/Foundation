# Nursery organism line, v0.2 to v0.5: what we are learning, what is missing, what we have (2026-09-26)

- **Method:** three Sonnet lenses (evidence ledger, adversarial critic, first principles) read the v0.2–v0.5
  artifacts, the surveys and the program docs.
- **Raw output:** `lenses.json`. The synthesis was written by the coordinating session.
- **Evidence levels:** v0.2 and v0.3 are registered and adjudicated (no credit). v0.4 and v0.5 are dev-seed
  diagnostics only, unregistered and on unpushed branches.

## What we are learning

1. **Memory obeys the retention–plasticity law.** Sharing a variable means forgetting; segregation is the
   only escape. This is now reproduced end to end on the substrate: with hold, A after B equals A per cue,
   and the NO-HOLD and SHARED-read controls fail as `RetentionPlasticity.lean` predicts (dev).
2. **A locked meta-oscillator is one degree of freedom.** NPD buys addresses, not storage per address;
   information must live in relations between and within meta-oscillators (v0.4 dev, consistent with
   `WeightedDirectedQuotient.lean`). The NestedDepth "deep NPD is pattern separation" framing needs this
   qualification.
3. **Reads must be gated as well as writes.** A phase-only substrate cannot gate reads. Amplitude
   (engagement, the canon's N_active) is the missing organ; with it, winner-take-all gating is native
   (v0.4/v0.5 dev).
4. **Hermitian bond phases are a real capacity gain.** This is proven (only the symmetric part of a real K
   acts) and seen in 15/15 seed-by-body pairs (v0.3, registered).
5. **Learning signal and addressing are the weak points.** EP barely reaches hidden units, and the organism
   cannot yet discover stable addresses under noisy cues. Every piece that works was hand-shaped: modules,
   inhibition, vigilance, commit streak.
6. **Canonical capital and NPD miss the structure that forms.** Capital fell while accuracy rose (v0.3,
   registered). Either the instrument or the metric must change. A quotient (meta-oscillator) NPD
   instrument exists in Lean but is not wired.

## What is missing

- **The Gate's own comparison arms have never been run:** a KV/lookup store at equal memory, a random
  reservoir plus trained readout, a backprop/AKOrN upper bound, and heat accounting. We cannot yet say the
  oscillator substrate adds anything over a lookup table. At its best, v0.5 is a competitive-learning
  key-value store on oscillators.
- **W0 tests memorization of 12 associations, not intelligence.** There is no capacity ladder, no
  generalization or composition, and no R5 (revision) or R6 (transfer).
- **Retention over time is untested.** R3 is restart fidelity only, and the G1 basin theorem is missing.
- **Structure is designed, not grown.** Growth by allocation and hidden-unit recruitment are both absent.
- **Validation is thin.** v0.5 went through about 15 iterations on dev seeds 101–102 (an overfitting risk)
  and nothing in v0.4/v0.5 is registered.
- **No isolating test of oscillator substrate vs generic energy-based model.**

## What we have

- **A governed pipeline:** registration, independent review and adjudication, run cleanly twice. Frozen Gate
  thresholds make version-to-version comparison legitimate.
- **Registered facts:**
  - v0.2: native learner fails R2 and R4; exact restart holds; oracle 0.97.
  - v0.3: Hermitian R2 pass; R4 fails everywhere; the capital/NPD readouts.
- **A verified amplitude substrate:** a Stuart–Landau gradient system with native winner-take-all gating.
- **A segregated-register organism** that reproduces perfect retention under hold, plus CRM keys (the best
  balanced dev result: A 0.66, B 0.58, A after B 0.51).
- **The Lean memory chain and validated canon mechanisms,** mapped in `mechanism_harvest_2026-09-26/` and
  `memory_retention_canon_2026-09-26/`.
- **Instruments:** vendored canon metrics, the meta readout, per-cue and address logs.
- **Recorded negatives:** NullBroadcast; selective gating is futile; DEPTH-NEUTRAL; steering port failure;
  rigid modules store one pattern; plastic L–L bonds collapse the output.

## Recommended order

1. **An honest checkpoint:** run the comparison arms (KV, reservoir + readout, v0.3 phase-only) and the v0.5
   best design on fresh registered seeds.
2. **Evolve the world** so the Gate can tell a mind from a cache: a capacity ladder, a compositional or
   generalization rule, and R5 revision.
3. **Test the thesis directly:** a quotient/meta-oscillator NPD plus amplitude-aware (N_active) capital
   instrument. Does capital track learning in the amplitude organism?
4. **Then organ work:** native growth by allocation (the energy-descent receipt as the allocation gate) and
   hidden recruitment.
