# Content-addressed wire preregistration referee — 2026-07-18

**Packet:** `LM-WIRE-CONTENT-ADDRESS`

**Review kind:** preregistration / design

**Referee:** `fresh-wire-address-prereg-referee`

**Session:** `20260718T031840Z-fresh-wire-address-prereg-referee-01cc89a7`

**Reviewed current PROPOSED HEAD:** `6d23fdf01525b0ff0166c039c760fa0828886cf5`

**Frozen preregistration commit:** `ae192a738bed53cedf10fac26a459e653bf65871`

**Frozen preregistration SHA-256:** `1440443cc5c70364678d23ea47ee3c5f7b740f56b3e3160e66741741521a7d58`

**Freeze-candidate receipt:** `20260718T031701Z-LM-WIRE-CONTENT-ADDRESS-artifact-f97d54aa813b`
**Verdict:** **FATAL**

## Independence statement

I performed this review from fresh context. I am not the packet scout, author, builder, executor,
adjudicator, or integrator. I rebuilt the review from the current Git tree, the content-addressed
preregistration and receipt, the pinned parent and Foundation sources, the Lean boundary, and the
control-plane records. I did not inherit or treat the author handoff's claims of prior design or
formal/runtime `PASS` as evidence, and I did not rely on any prior review of this packet. I ran no
smoke, calibration, or verdict seed. I did not edit the packet or events and did not invoke
`record-referee`, `transition`, or any scientific rig.

## Material inspected

- Current clean branch HEAD and packet history through the proposal and author handoff.
- `program/packets/LM-WIRE-CONTENT-ADDRESS.json`, `program/policy.json`, packet/event schemas,
  `program/README.md`, active sessions, WIP occupancy, and `./foundationctl check --strict`.
- Frozen preregistration bytes and artifact receipt. The byte count and SHA-256 match the packet and
  Git blob at `ae192a7`; the preregistration is unchanged at current HEAD.
- Pinned Foundation formal boundary `Foundation/Rung0_Substrate/ContentAddressedWire.lean` at
  `046107257d5ae43fe3ee33791d4eaa20056d2f30` and SHA-256
  `14aa349864e1b73dbba1569d0bfd72065004a6ed593157d8274aecf35cdaa3eb`.
- Parent router preregistration, rig, report, results, and margins at
  `16f469589c46948ab15b5cee2a02616f8dd93a09`; parent energy scout rig/results at
  `704de82d209b903847680b0375ce56fa3c032ebb`. Every packet-listed parent hash matches the exact
  Git blob, not the parent's dirty working tree.
- Foundation energy note at `999525fe123ad4e79fb8f57dd370810e1fec7d67` and the steering
  preregistration, rig, report, and result at `70f63289020e57a6466ec09987dcd1fe4c45aa47`. Their listed
  hashes match current bytes.
- `LM-ROUTING-DIRECTIONAL`, the generated program state, and the repository's symmetric-selection,
  reportability, source-verification, and empirical-lifecycle rules.

## Numbered findings

### 1. FATAL — the primary comparison knowingly violates the symmetric-selection prime directive and the packet's own matched-control criterion

The repository rule is exact: in a comparison, either both arms have hyperparameters/operating points
selected on held-out data or neither does (`AGENT.md:18-26`). The packet's own success criterion likewise
requires controls to match row/force budget, effective gain, and optimization/selection budget
(`program/packets/LM-WIRE-CONTENT-ADDRESS.json:202`). The preregistration freezes the opposite:

- A is fixed at the mined parent choice `beta=8` and is forbidden any tuning
  (`docs/CONTENT_ADDRESSED_WIRE_PREREG_2026-07-18.md:190-197`).
- H is explicitly said to receive “more selection privilege than A,” then receives 768 adaptive
  candidate evaluations, target-label accuracy/margin selection across eight calibration worlds, and a
  searched log-gain (`:234-267`).
- J and K are explicitly not optimized (`:269-272`), while E/F/G receive a different analytic
  calibration procedure (`:217-232`).
- H is not even row-stochastic at its selected operating point: after epsilon row division it is
  multiplied by `exp(v_25)`, with `v_25` searched over `[-4,4]` (`:245-249`). Its row mass and effective
  gain are therefore not matched to A's approximately unit-mass operator, contrary to the packet text.

This asymmetry is conservative only for one desired positive framing; that does not cure it. The program's
scar is precisely that selection asymmetry has no trustworthy direction. It can also manufacture
`STATIC-SUFFICES-CONTENT-WIRE` against a fixed A. Moreover, a candidate cannot be frozen while contradicting
its own success criterion.

**Required repair:** separate two estimands or match them. A faithful replication panel may keep the exact
parent A fixed, but every gating comparator in that panel must also be fixed without result-selected
operating points; H may then be a clearly non-gating adversarial diagnostic. A comparative capability
panel must instead give A and H genuinely matched held-out selection budgets with frozen search spaces,
objectives, folds, and row/force/gain constraints, then score both on untouched verdict worlds. Do not call
extra compute, a dummy search, or a one-sided gain search “matched selection.” Reconcile the packet success
criterion with the actual arm contract before re-receipting.

### 2. FATAL — the seed firewall does not freeze an executable random experiment

Section 4 gives only the schematic preimage
`packet_id | namespace | root | world_index | trial_index | substream` and lists categories of substreams
(`docs/CONTENT_ADDRESSED_WIRE_PREREG_2026-07-18.md:280-300`). It does not freeze:

- the exact UTF-8 byte grammar, delimiter bytes, integer rendering, or domain/version prefix;
- the literal namespace and substream string for every draw;
- sentinel values for world-level objects such as keys when the preimage always contains `trial_index`;
- whether optimizer and random-static PCG64 are seeded once and consumed sequentially or reseeded per
  generation/candidate/matrix element;
- the seed tuple for the wrong-query Gaussian and each permutation/intervention draw;
- the exact target-order permutation call and stream;
- an explicit finite set or extraction rule for “every explicit seed” in the pinned Foundation sources.

`STATIC_OPT/717041` and `STATIC_RANDOM/717043` are prose shorthands, but the preceding formula has separate
namespace and root fields. Multiple incompatible implementations satisfy the text and produce different
worlds, optimizer traces, controls, and verdicts. Binding whatever the builder later chooses into an
execution manifest does not make that choice preregistered; it moves scientific randomness behind the
freeze.

**Required repair:** freeze a versioned canonical seed-preimage grammar and a complete draw table covering
every world-, trial-, arm-, optimizer-, target-order-, and intervention-level random object. Include fixed
sentinels and PCG consumption/reseeding rules plus several digest-to-uint64 test vectors. Replace the source
scan prose with a pinned, reviewed quarantine set or a deterministic, narrowly defined seed extractor whose
output is itself hashed. The independent verifier must reproduce the vectors before accepting artifacts.

### 3. FATAL — the declared replication unit is not the unit used by the primary and equivalence inference

The preregistration correctly says the eight verdict worlds are the replication units and trials are
repeated observations conditional on a world (`docs/CONTENT_ADDRESSED_WIRE_PREREG_2026-07-18.md:302-305`).
It then uses ordinary binomial Wilson intervals over all 512 trials for A and every content-blind control
(`:350-375`) and an ordinary zero-event Clopper-Pearson bound with `n=512` for A/I disagreement
(`:398-409`). These calculations treat balanced, world-clustered observations as the inferential units.
The “conditional on the eight frozen worlds” label is honest, but it does not support a replication-level
confidence claim across key worlds. Only A-H receives any world-level bound; A's `>0.90`, each H/J/K/L
`<0.50`, all intervention thresholds, and A/I equivalence have no corresponding world-level uncertainty
gate. Per-world observed inequalities are not confidence bounds.

The result is a split ruler: the document names worlds as replicates, but the positive token and
`DIRECT-ATTENTION-EQUIVALENT` obtain their advertised 99% precision mainly by counting conditional trials.
The latter token also calls zero label disagreement “equivalence” even though it tests neither output-vector
distance nor raw score/margin equivalence; the prose caveat at `:411-412` is narrower than the token name.

**Required repair:** decide which claim is being made. For generalization across exact-key worlds, freeze a
world-level paired procedure for every gating inequality and intervention (preferably a finite-sample
nonparametric/sign or randomization construction suitable for `n_world=8`, or a justified hierarchical
model), and define multiplicity/intersection-union handling. For a finite test-set demonstration only,
remove replication/inferential overtones and state that the intervals are conditional descriptive
summaries. Compute A/I disagreement at the declared replication level and rename the token to what is
actually tested, such as `DIRECT-QKV-ENDPOINT-LABEL-AGREEMENT`, unless a frozen vector/margin equivalence
margin is added.

### 4. SERIOUS — two causal-intervention clauses still leave builder or interpretation degrees of freedom

The key and payload derangements say to “apply `r -> (r+1) mod 4`” without specifying whether the old item at
`r` is written to `r+1` or the new item at `r` is read from `r+1`
(`docs/CONTENT_ADDRESSED_WIRE_PREREG_2026-07-18.md:320-326`). Those conventions imply opposite physical
target banks. The no-match panel normalizes affinities only over source banks after excluding query-query
edges and gates only their relative entropy plus endpoint bank counts (`:327-346`). It can therefore pass
when absolute source-directed mass and delivered payload are essentially zero, or when a large undifferentiated
payload mixture is delivered; it does not distinguish abstention from diffuse transport.

**Required repair:** give explicit old-index/new-index array equations and expected target-index equations for
both permutations. For no-match, freeze an absolute source-mass and payload-response interpretation: either
an abstention gate with payload-norm/projection ceilings or a declared diffuse-mixture target with quantitative
vector/magnitude bounds. This is a punch beneath the three redesign blockers, but it must be folded into the
next candidate.

### 5. CLEARED — provenance, token cage, formal/runtime boundary, and lifecycle mechanics are otherwise honest

The source pins are unusually good. All listed parent and Foundation hashes checked out; the preregistration
preserves the N=40 prose/N=24 execution discrepancy, the 1,800 default/24,000 persisted optimization budget,
the post-prereg task replacement, the normalization/gain confounds, and the oracle-steering negative. The
strongest primary token is explicitly clamped, exact-key, microcosm-scoped; `LM-ROUTING-DIRECTIONAL` remains
`frontier`; retained memory, semantics, N2 steering, learning, language, and architecture promotion are caged.

The Lean file proves the operator identities the preregistration attributes to it and no trajectory or
routing theorem. The ideal/runtime epsilon and row-shift seam is explicitly assigned to the verifier, and the
missing general masked-row positivity theorem is disclosed. I found no formal token promotion or scalar-
Kuramoto/vector-Lohe substitution.

The working tree was clean before this report. Strict validation returned `26 claims, 11 packets, 61 events,
18 organs, 181 Lean nodes`. The packet is legally `proposed`; author/referee and later lifecycle roles are
separated; the freeze-candidate receipt is exact; no builder session or experiment artifact exists. WIP is at,
not above, its limits: 5 active packets globally and 3 empirical packets. These clean mechanics do not cure
findings 1-3.

## Disposition

Do not freeze or build this candidate. Findings 1-3 require a new preregistration artifact hash and a fresh
review; finding 4 must be folded at the same time. No scientific seed should run under the present candidate.
