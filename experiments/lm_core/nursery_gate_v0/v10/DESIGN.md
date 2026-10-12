# Nursery v0.10: the next leg — R4 retention, R5 revision, R6 chaining (dev record)

**Start (2026-10-11, Michael: "Move on to the next leg").**
- v0.9.2 (Decision 3673ac70) passes GEN_G1/G2 and R2 on all seeds.
- It fails the three rungs that have no mechanism:

| Rung | Registered seeds 41–45 | Failure |
|---|---|---|
| R4 | 3/5 | B learned worse than A (0.58–0.76 vs 0.83–0.98); seed 42 keeps 66% of A's gain |
| R5 | 0/5 | changed-rule accuracy 0.0 on every seed; the old rule resurrects after delay |
| R6 | 0/5 | chained x→a at chance (0.20–0.31), no better than A-only or B-only |

## Canon map (read-only sweep, standing rule)

**R4:**
- **Protected innovation.** Write only along a cue's innovation (orthogonal to committed cues); committed readouts are
  exactly unchanged. Files: `ProtectedInnovationUpdate.lean:79`, `RegularizedProtectedInnovation.lean:40,85`,
  `SequentialAddressedLearning.lean:220`, `PhysicalNurseryGrowthRefinement.lean:671,1027,1046`.
- **EP decomposition.** `CenteredEPRefinesTwoSlotProtectedUpdate.lean:276,384`: EP = ridge-protected update +
  residuals; an unprojected EP direction has no retention guarantee.
- **Laws.** `RetentionPlasticity.lean:114,160`: a shared direction means retention forces zero plasticity.
  `NonorthogonalAddressedLearning.lean:30`: collateral damage = overlap × gain × error.
  `AddressedBank.lean:50`: interference-free addresses ≤ rank (16 registers < 24 cues).
- **Precedents.** B13 projected learner (`substrate_hybrid/rr03_b13_projected_learner_v1`): 784/784 retained.
  Parent CONTINUAL_LOOP: segregated stores 1.000 through 8 tasks.

**R5:**
- **Supersede.** Append the new rule with higher authority and invalidate the stale entries (parent REVISION_2026-07-22,
  `revision_loop.py`: changed cue 1.00, others 1.00, stale resurfacing 0.00).
- **Mismatch-gated bounded writes:** SH05 (`ContinualAssociationControls.lean`).
- **Own corpus.** The v0.9 Decision P2-4: R5 fails under the organ-only read (0.17) but not under vote_fam (0.62).
  learners_v08 invalidates archive entries only in one branch, so stale entries replay.

**R6:**
- No learned-composition theorem exists.
- **Output-to-cue RE-ADDRESSING** with margin admission (`BoundedSuccessorActuation.lean:242`, `FiniteSuccessorTrajectories`,
  safeHop): decode the output after x and re-present it as the cue for o→a. In world1 (`world1.py:127-140`) o is an
  output pattern in A′ and a cue in B′.
- Directed couplings cannot carry order in Kuramoto energy (`ReciprocalTwoSlotSuccessorRepresentation`): direction must
  come from port typing.
- Learned K_succ lines are negative (SELF_PREDICTION FAIL; Lane A unresolved).

## Plan
1. **R5:** let the fast system answer familiar committed cues (D33 tests this read). Supersede on revision: invalidate
   the changed cue's stale archive and prototype entries so sleep cannot resurrect the old rule.
2. **R6:** a two-hop read. Settle on x; decode the output (o); re-present it as a cue with margin admission; read the
   action.
3. **R4:** protected-innovation projection of the dense organ's EP write off committed-cue prototypes; and the register
   capacity / overflow path.

## Dev probes (code in v09/ for imports; copies here)

**D33, R5 read path** (bandit, dev 101–104): answering familiar cues from COMMITTED registers (the fast system) raises
B by 0–0.08 and A-after-B by 0.02–0.05 on 3 of 4 seeds, but the changed cue stays at 0.0. The reopened register stays
UNCOMMITTED: the organism found the new action only 0–4 times in 10 episodes, against a 6-reward commit streak. So the
read falls back to the dense organ (old rule) and the old rule resurrects. **Revision needs supersede semantics**
(elimination exploration, authority on the first success, retiring stale evidence), not only a different read. → D35.

**D34, R6 output-to-cue RE-ADDRESSING hop** (canon `BoundedSuccessorActuation` hop / safeHop):
- Settle on the cue with its best register engaged.
- Read the output pattern p.
- If p is familiar as a cue, answer with the read of p.

Chain x→a goes 0.258 → **1.000** on 4/4 dev seeds (A-only 0.224, B-only 0.27). The hop also fired on the o-cues and
broke direct o→a (0.95 → 0.25).

**D34b, the GUARD: re-address only when the cue is UNFAMILIAR and its recalled consequence is familiar.**
- chain x→a **0.958–1.000** (R6 4/4); o→a preserved at 0.93–0.99;
- G2 held-out 0.891 → 0.907 (the hop fires on 0–7% of held-out cues);
- bandit A/B/A-after-B unchanged (the hop never fires).

**R6 is solved on dev by guarded re-addressing:** two-step inference through the body's own output.

**D35, the combined v0.10 dev learner** (`learners_v010_dev.V010`: supersede + guarded hop + fast-system read; dev
101–104):
- **R6 4/4** (chain 0.60–0.99).
- **R5 still fails** (new rule 0.00–0.08). Supersede triggers, but ONE register write cannot overturn a consolidated
  association (~90 writes), so the register keeps answering the old action, fails, reopens, and oscillates.
- **The fast-system read for all familiar committed cues hurts direct o→a** (0.93–0.99 → 0.42–0.74).
- Retention gain kept 0.89–1.15; G2 0.898; G1 0.988.

**D35b, V010b:**
- (1) WRITE-UNTIL-VERIFIED supersede: repeat the register write until the register's own settle decodes the new action,
  ≤ 8 writes (canon: flip time ≈ prior strength ÷ per-write progress; SH05 bounded writes).
- (2) AUTHORITY read: only superseding registers answer their cue.

| Seed | new-rule accuracy | old rule after delay + restart |
|---|---|---|
| 101 | **0.542** | 0.333 |
| 103 | 0.292 | 0.667 |
| 102 | 0.0 | 0.917 |
| 104 | 0.0 | 1.0 (never rewarded in 10 episodes) |

R6 still 4/4; direct o→a partly recovers (0.59–0.95). D35c traces seeds 102/104 (suspect: the θ_protect gate ignores
failures on presentations that match their register below 0.70, so the register never reopens).

**D35c, revision traces** (seeds 102, 104):
- **Seed 102:** supersede works (verified in 2 writes), then a RECALL error on a noisy presentation (the register
  produced 0, not 3) is treated as a rule change and reopens the register, which ends uncommitted.
- **Seed 104:** presentations match the register at 0.55–0.69 < θ_protect, so every failure is ignored as ambiguous
  and the register never reopens. **The reconsolidation gate blocks revision outright.**

**D35d, V010c** (recall error vs rule change; 2-ambiguous-failure confirmation): new rule 0.38/0.58/0.21/0.38 on all
4 seeds (old after restart 0.04–0.75); R6 4/4, o→a 0.90–0.95. **But retention drops** (gain kept 0.76, 0.71):
confirmation also reopens A registers during B learning.

**D35e, V010d** (authority read at θ_new; retire duplicates; same-stimulus confirmation): new rule
**0.625/0.625/0.50/0.333**; others ≤ 0.03; old after restart 0.0–0.46. Retention still 0.69 on seed 104: the same B cue
misrouted repeatedly passes the same-stimulus check.

**D35f, V010e:** a STIMULUS-IDENTITY reopen gate (via the noise-averaged prototypes) replaces failure counting, and the
supersede is verified on the prototype pattern too.

**D35f, V010e: STIMULUS-IDENTITY reopen gate** (an ambiguous failure reopens a register iff the presentation's
prototype is the register's own stimulus) plus prototype-verified supersede:

| Seed | new rule | old rule after restart | gain kept | R5 |
|---|---|---|---|---|
| 101 | 0.583 | 0.25 | 0.94 | ✗ |
| 102 | **0.833** | 0.04 | 0.96 | **✓** |
| 103 | **0.792** | 0.21 | 1.11 | **✓** |
| 104 | 0.042 | 0.79 | 0.74 | ✗ |

R6 4/4. Retention recovers on 3/4 seeds.

**D35g, V010f** (register identity from its KEY): bit-identical to D35f.

**D35h, seed 104 trace:**
- **PROTOTYPE COLLAPSE in the bandit world:** 24 cues → 7 prototypes.
- θ\* = 0.36 (derived for factor worlds from the other-cue MEAN 0.22 and S(1) = 0.50) merges distinct same-action
  random cues, whose matches reach the other-cue tail (p95 0.433).
- The revised cue matches no prototype (0.27–0.48 < θ_fam 0.50), so identity fails and the gate never opens.

**D35i, V010g: SIZE-AWARE joining from the L1 law.** θ_join(n) = (p95_other + S(n))/2, with p95_other = √(ln 20/d)
= 0.433 and S(n) the n-member self-match. Values 0.465 (n = 1), 0.504, 0.549, → 0.566. Tested on all suites, because
prototypes also feed the rule organ.

**D35i, V010g (size-aware joining replaces θ\*):**
- R5 0.875 / 0.75 / 0.58 / 0.0; R6 4/4.
- **G2 0.66 and G1 0.79: the rule organ NEEDS the coarse θ\* clustering.**

**D35j, V010h: TWO GRANULARITIES.** Coarse θ\* clusters feed the rule organ and familiarity (v0.9.2); a separate fine
size-aware IDENTITY table is used only by the revision gate.
- R5 0.375 / **0.792** / 0.417 / **0.583** (seed 104 unblocked); R6 4/4; G1 0.986; G2 0.849; gain kept 0.74–1.1.
- **Remaining leak:** the late revision episodes are correct (4–6 of the last 6), but tested accuracy is 0.38–0.79 and
  the old rule shows up 4–54% of the time. The authority read routes by KEY match, so noisy presentations fall through
  to the dense organ's stale answer.
- → D35k: IDENTITY-routed authority read (the stimulus's fine identity is bound to the superseding register).

**Physical reading:** two memory resolutions, a coarse GIST for generalization and fine IDENTITY for episodic
correction, as in the hippocampal pattern-separation vs neocortical-gist story.

**D35k, V010i** (identity-routed authority read): R5 0.46/0.79/0.42/0.58; G2 0.852. Barely changes anything, so routing
is not the main leak.

**D35l: the REGISTER itself is split** (seeds 101, 103). Forced to answer every test presentation of the revised cue,
the right register (key match ≈ 0.7) gives the new action on 33–54% and the old on 33–50%; the dense organ is 96–100%
old. Verified writes BLEND the new action over the old association in the register's output couplings.

→ D35m, V010j: CLEAR-AND-REWRITE supersede. A register is the memory of ONE stimulus, so superseding replaces its
output map: its hidden↔output couplings are cleared (full depression) before the verified writes.

**D35m, V010j** (clear-and-rewrite supersede), tuned seeds 101–104:
- R5 new rule **0.875 / 0.833** / 0.583 / 0.417 (core 2/4).
- Old rule after restart 0.08 / 0.0 / 0.42 / 0.46; others ≤ 0.06.
- G2 0.833.

**D35n, V010j on UNTUNED dev seeds 105–108** (the R5 variants were iterated on 101–104):

| | Result |
|---|---|
| **R5 core** | **3/4** (0.79 / 0.50 / 0.83 / 0.875; others ≤ 0.04; old after restart 0.0–0.33) |
| **R6** | **4/4** (chain 0.83–1.00; controls ≤ 0.26) |
| retention (gain kept) | 0.82–0.96 (all ≥ 0.8) |
| B | 0.54–0.86 |
| G1 | 0.982 |
| G2 | **0.830** |

**Across 8 dev seeds:** R5 core 5/8, R6 8/8.

**Open before any registration:**
1. **The G2 regression:** 0.898 under V010 → ~0.83 once the revision machinery (V010c+) is added. Isolate which
   component fires in factor worlds.
2. **R5 is not yet all-seed** (the Gate needs every seed).
3. **R4:** B learning (0.54–0.91) — register capacity / protected-innovation write.

## Order (Michael: "do it in that order"): 1. the G2 regression → 2. R5 all-seed → 3. R4 B learning

**D36, G2 regression isolated** (dev 101–108; `probe_d36_g2_regression.py`):

| Class | G2 mean | min | identity reopens per run |
|---|---|---|---|
| V010 | 0.895 | 0.854 | 0 |
| V010c | **0.903** | 0.854 | 0 |
| **V010e** (identity gate) | **0.832** | 0.736 | **~106** |
| V010h, V010j | 0.826–0.832 | — | 108–114 |

- **The stimulus-identity reopen gate alone causes the regression.** In a world whose rules never change it reopens
  committed memories ~106× per run (v0.8 protected only ~10 ambiguous failures).
- **The result is a churn loop:** reopen, uncommitted, failures, recommit, reopen.

→ **V010k: MISMATCH-GATED revision for every committed memory** (canon SH05).
- A committed register remembers its committed action.
- A failure WITH that action means the rule changed: reopen, identity-gated.
- A failure with a DIFFERENT action is a recall error: reinforce the remembered action (verified writes), no reopen.
- Implemented through a `_reopen_decision` hook in V010.episode, whose default reproduces v0.8 exactly.

**D37, V010k** (mismatch gate for all committed memories, identity gate kept): G2 0.821 (one seed 0.312); identity
reopens still 50–166 per run; R5 core 1/8. A MISROUTED SIBLING looks exactly like a rule change from the register's
side (it gives its own, correct action, which is wrong for the sibling). Only identity separates them, and fine identity
confuses siblings early, before the new sibling has a prototype of its own.

**D38, V010m** (θ_protect := the derived own/other boundary θ_join(n_acc) ≈ 0.47–0.57; identity gate removed):
G2 **0.795** (min 0.708; protected 0–1 per run); R5 core 4/8; retention 5/8. **NO SINGLE MATCH THRESHOLD SERVES BOTH
RUNGS.** In a compositional world, misrouted siblings (0.5–0.6) overlap a memory's own noisy presentations.
Structured generalization needs strong protection; revision needs the revised cue through.

→ **D39, V010s: SEQUENTIAL CHANGE DETECTION** (CUSUM / Wald SPRT).
- Evidence over time separates them: a stable memory fails at its own base rate ε_w; a changed rule fails every time
  the remembered answer is given.
- A failure of the REMEMBERED action adds log(1/ε_w); a success resets the statistic.
- Reopen at log(1/α), α = 0.01 (the convention). Recall errors and sub-routing failures are protected. No identity gate.

**D39, V010s CUSUM: STEP 1 DONE** (dev G2/bandit 101–108, chain 101–104):

| | Result |
|---|---|
| **G2** | **0.898** (min 0.854), back to the pre-revision level (V010 0.895) |
| CUSUM reopens in G2 | **0** (a stable world never reopens) |
| retention (gain kept ≥ 0.8) | **8/8** |
| R6 | 4/4 |
| R5 core | 3/8 (0.75, 0.875, 0.833 pass; others 0.04–0.67) |

Evidence over time is the principled separator that no match threshold could provide. → Step 2: R5 on all seeds
(traces of seeds 107/103: D39b).

**D39b traces** (V010s; revision episodes after the rule change):
- **Seed 107:** the revised cue never reaches the committed memory that holds the old answer. Its presentations land on
  uncommitted registers (4, 14), which learn the new answer but don't commit within 10 episodes. At test, the familiar
  cue is read from the dense organ: old answer.
- **Seed 103:** the main register supersedes correctly. A second committed register with the old answer still captures
  part of the test presentations (0.46 new / 0.46 old).

**D40, V010t** (stale-duplicate retirement + surprise-driven supersede):

| | Result |
|---|---|
| G2 | 0.897 (min 0.854); 1 surprise supersede in 8 stable runs |
| retention | 8/8 |
| R6 | 4/4 |
| R5 core | **5/8** (101, 104, 105, 106, 108); fails 102 (0.667), 103 (0.583), 107 (0.292) |

**AUDIT, my wiring bug.** V010s/t disabled the identity REOPEN gate by blanking `_proto_of`. That also blanked the
identity BINDING (V010i) that routes authority reads. So D39–D40 ran without identity-routed authority reads: superseded
stimuli whose test presentations missed the authority register by key match fell back to the dense organ's stale
answer. → **D41, V010u:** fine-identity lookup restored, only the gate disabled (`_register_stimulus` → None);
surprise supersedes bind identity like ordinary ones.

**D41, V010u** (identity routing restored): R5 still **5/8** (G2 0.897, retention 8/8, R6 4/4). Identity binding wasn't the
main leak: bound identities are young (one presentation, sims 0.44–0.61 < their threshold).

**D41b, read-path traces at test** (24 presentations of c*):

| seed | rev_new | who answers the test presentations |
|---|---|---|
| **102** | 0.667 | Authority register 2 captures all and answers new on ~79% of settles. **Unreliable recall.** |
| **103** | 0.625 | Authority register 7 captures all and answers new on ~42% of settles. **Unreliable recall.** |
| **107** | 0.292 | The revised stimulus SPLIT over young registers 4 and 14. A one-presentation key matches its own stimulus at mean S(1) ≈ 0.50 = θ_new, so half the presentations recruit duplicates. Uncommitted register 4 captures 20/24 → dense organ → old answer. **Duplicate split.** |

"Verified" had meant a MAJORITY of 4 settles on ONE presentation. → **D42, V010v:**
- **(a) Reliable rewrite.** Writes continue until ALL settles decode the new action on the current presentation plus up
  to 3 remembered presentations of the stimulus (pass probability p^B). Each write refreshes the key from that settle,
  so the memory inherits the stimulus's accumulated evidence.
- **(b) One stimulus, one memory.** Other registers that capture the cue are retired at the grant.
- **(c)** The authority read routes among COMMITTED registers only.

## Substrate ledger (Michael 2026-10-11: every mechanism from the same oscillator primitives; a digital controller is
expected, limited to I/O, clock and a few broadcast scalars, as neuromodulators are)

Classes: **S** = substrate dynamics, **B** = global broadcast scalar from the controller, **D** = digital scaffold (to be replaced).

| Mechanism | Class now | Intended physical form | Status |
|---|---|---|---|
| Settling, answering, cue clamp, gating, silencing | S | — | simulated physics |
| EP contrast writes (registers, dense organ) | S + B | local contrastive plasticity; B = free/nudged phase signal | arithmetic digital, statistics physical |
| Reward | B | broadcast reward / RPE scalar | — |
| Wake / sleep / replay phases | B | broadcast phase; pacemaker clock | — |
| Pacemaker phase reference | S (field) + B (clock) | constant field on hidden units | dev |
| Rule-organ values (consistency rule) | D (closed form) | coherence-gated plasticity as coupling dynamics | Lean (averaged) |
| Rule-organ drives | S | body replay, measured triple moments | v0.9.2 |
| CUSUM reopen | D | per-register slow mismatch integrator; reopen = escape over a barrier ΔE ≈ kT·ln(1/α) | hypothesis |
| Commit / consolidation | D | basin deepening (barrier raise) | — |
| Familiarity (θ_fam vs prototype table) | D | resonance / lock strength of a clamped cue on stored keys | — |
| Prototype / identity tables, archive | D | the register keys themselves + generative replay | blocked: recall precision |
| Authority, arbitration, retirement | D | winner-take-all by mutual inhibition; retirement = key depression | inhibition exists |
| Reliable rewrite loop | D | reward-gated plasticity held on until output lock strength crosses the bound | — |
| Chaining hop | S-ish | output → input feedback loop | simulated by re-presentation |

Scaffold count (D rows): **8**. The aim is for this to fall release by release.

**D42, V010v** (reliable rewrite, one stimulus one memory, committed-only read):

| | Result |
|---|---|
| **R5 core** | **6/8.** Unreliable recall fixed: 102 0.667 → 0.875, 103 0.625 → **1.0**; 104, 105 → 1.0. Fails 101 (0.667), 107 (0.417). |
| G2 | 0.895 |
| R6 | 4/4 |
| retention | 7/8: **108 fell to 0.75** |
| G2 seed 104 | **8 grants + 18 retirements in a stable world** |

Diagnosis of the side effects:
- **G2 104:** V010c's authority episode still reopened an authority memory on ONE failure of its remembered action,
  bypassing CUSUM. In a stable world, misrouted siblings did this and cascaded into supersedes and retirements.
- **Bandit 108 retention:** a surprise supersede during B training. A new B stimulus shared the coarse θ* gist of an A
  stimulus, so its reward looked like a contradiction, and the grant then retired A's registers.

→ **D43, V010w:**
- CUSUM governs every reopen, including authority memories.
- Only UNCOMMITTED duplicates are retired.
- Surprise requires the stimulus's own mature FINE identity with a different action.
- Key inheritance at every grant.

**D43, V010w:**

| | Result |
|---|---|
| R5 | **7/8** (101 → 0.875, 102 0.917, 103 0.917, 104 1.0, 105 1.0, 106 0.958, 108 0.917; 107 0.292) |
| retention | 8/8 |
| R6 | 4/4 |
| G2 | **0.876** (min 0.812) |

The fine-identity surprise fired MORE in the factor world: 0–2 per run, each costing 0.03–0.07. Sibling cues exceed the
identity boundary, which was derived for random cues. And `_retire_stale` then retired the SIBLING's legitimate memory.

**D43b** (V010w, seed 107 at test): the presentations are captured by committed register 13, which holds the NEW answer
(mem 2, says 2), but it committed through the ordinary streak, so it has no authority. The read goes to the dense organ:
old answer. The fast memory is right but isn't consulted.

**D44, V010x** (surprise as SEQUENTIAL evidence per stimulus identity):
- A reward with the identity's own action resets S_X; a contradicting reward adds log(1/ε_X); grant at log(1/α).
- In a stable world the stimulus itself keeps confirming, so sibling confusions never accumulate. After a real rule
  change the stimulus never confirms again.

| | Result |
|---|---|
| **G2** | **0.898** (min 0.854) |
| reopens / surprises / retirements in G2 | **0 / 0 / 0** |
| retention | **8/8** |
| R6 | **4/4** |
| **R5** | **7/8** (107 → 0.583: old answer 0.083, other actions 0.33) |

**Every remaining decision is the same derived rule:** act when sequential evidence log(1/ε) crosses log(1/α). The
only constant is the false-alarm rate α = 0.01, a convention.

## Lean: `Foundation/Rung0_Substrate/EvidenceGatedRevision.lean`

Dev, not imported. Kernel-checked from the main checkout; axioms propext, Classical.choice, Quot.sound only.

| Theorem | Content |
|---|---|
| `stat_eq_inc_mul_run`, `opens_iff_run` | the reset-CUSUM is inc × the current remembered-action failure run; it opens at k = ⌈h/inc⌉₊ |
| `liveness` | after a genuine rule change, opens within k trials, whatever the history |
| `window_all_fail`, `gate_window_le_alpha` | under independent Bernoulli(ε) trials (product measure), a k-window opens with probability exactly εᵏ ≤ α |
| `one_mismatch_window` | the canon `mismatch_opens` gate is k = 1: false-open probability ε per trial, which breaks the α budget whenever ε > α. This formally explains the D36 churn. |
| `example_latency` | ε = 1/10, α = 1/100 → k = 2. Matches D39b: reopen on the 2nd routed failure. |
| `barrier_gate_correspondence` | with the canon's EXTERNAL Kramers receipt, a barrier B ≥ T·log(A·H/α) keeps escape ≤ α. A protected memory realizes the same α budget, with B/T in place of log(1/α). |
| `unanimous_pass`, `unreliable_pass_le` | a unanimity check of B settles passes a register of reliability p ≤ q with probability ≤ qᴮ |

Not covered: an estimated ε̂, a union bound over a horizon of overlapping windows, average run length, and a proof
that the substrate realizes the barrier.

**D44b traces** (V010x, seeds 107/108): the authority register now captures the revised stimulus's test presentations.
A SINGLE settle recalls the new answer on only ~60% / ~75%. The rewrite was verified on B = 4 settles, and wake actions
integrate 4 settles, but the test read used 1.

**D45, V010y** (the authority read integrates the same B settles; physically, a longer readout window):

| | Result |
|---|---|
| **R5** | **8/8** (new rule 0.833–1.0, others < 0.09, resurrection ≤ 0.083) |
| G2 | 0.898 (0 reopens, 0 surprises) |
| retention | 8/8 |
| R6 | 4/4 |

**STEP 2 DONE on dev.** Seeds 101–108 were the tuning seeds, so UNTUNED-seed validation is owed before registration.

## Step 3: R4 (B ≥ 0.70 held-out; A keeps ≥ 80% of its gain)

Retention holds 8/8; B is the bottleneck (0.44–0.85, 4/8 ≥ 0.70).

**D46, read-path at the B test** (seeds 106/105). Two causes:
- **(i) The fast memory is right but not read.** A committed register answers its B cue 24/24 (integrated), but
  familiar cues are read from the dense organ, which hasn't consolidated B (12/24).
- **(ii) No capacity.** 2–3 of 6 B cues have NO register: 13 committed memories for 9 learned stimuli (committed
  duplicates) exhaust the 16 registers, and the remaining B cues thrash the LRU recycling of registers in formation.

→ **D47, V010z:**
- **(c) Familiar read.** A familiar presentation captured by a committed register at θ_join(n) gets the register's
  integrated answer. This is the CLS reading.
- **(a) One stimulus, one memory at commit.** Committed duplicates with the same answer and key overlap ≥ θ_join are
  freed, with their outputs cleared.

V010zr = (c) only, as an attribution arm.

**D47, V010z** (familiar read + merge at commit):

| | Result |
|---|---|
| **B ≥ 0.70** | **8/8** (0.736–0.972; was 4/8) |
| A | 0.917–1.0 |
| **R4** | **7/8** |
| R5 | 7/8 |
| G2 | 0.885 |
| R6 | 4/4 |

Two regressions:
- 104 A retention 0.682.
- 106 revision reads the OLD answer (0.958).

**D47b/c audit:**
- Every A-phase merge was a TRUE duplicate. In B training, two DIFFERENT stimuli with the same action (cues 26/28,
  genuinely similar codes) were merged repeatedly: key overlap 0.59–0.68 ≥ θ_join ≈ 0.56. True duplicates overlap at
  0.75–0.88.
- In 106 the revised cue had NO committed memory at revision time, so no CUSUM evidence and no supersede. An
  uncommitted register and the dense organ kept the old answer.

θ_join is a presentation-vs-key boundary; two keys of one stimulus converge toward each other. → **D48, V010z2:**
key-vs-key merge boundary θ_merge = midpoint of
- the L1-law same-stimulus overlap S(n₁)S(n₂)/S(∞)² (0.86–0.93), and
- the organism's own measured different-stimulus tail: the max key overlap between committed memories with
  DIFFERENT answers.

Built as θ_fam is.

**D47zr, attribution** (familiar read only, no merging):

| | Result |
|---|---|
| R5 | 8/8 |
| retention | 8/8 |
| B ≥ 0.70 | 5/8 (103, 106, 107 fail) |
| G2 | 0.892 |
| R6 | 4/4 |

The familiar read is safe. The remaining B failures are capacity, which only merging addresses.

**D48, V010z2** (familiar read + key-vs-key merge boundary):

| | Result |
|---|---|
| **R5** | **8/8** |
| **retention** | **8/8** (104 0.804) |
| **B ≥ 0.70** | **7/8** |
| **R4** | **7/8** (106 B 0.569) |
| G2 | **0.891** (min 0.847) |
| R6 | 4/4 |

The cost to G2 of the R4 machinery is 0.898 → 0.891.

**D48b–d** (V010z2 audits):
- **106: every merge is a TRUE duplicate.** At the B test, 6 registers are in formation and 1 is free, so capacity isn't
  the issue. B cues 26/28/29 each have their OWN register in formation (~95% of their presentations), but it answers the
  same wrong actions for all 96 presentations (reward rate 2–8%; cue 28, rule 0, answered 1 on 80/96). Failure
  depression doesn't overcome the pull toward a similar A cue's action. **No exploration.**
- **104: false merges remain** between the similar same-action stimuli 26/28 (0.63–0.71 ≥ θ_merge). The measured
  different-stimulus tail only counts pairs with DIFFERENT actions. Retention holds at 0.804. Known weakness.

→ **D49, V010z3:** canon ELIMINATION (REVISION_2026-07-22: never retry a failed action) extended from revising
registers to every register IN FORMATION. The failed actions since its last success are excluded; success or recycle
clears the set. Implemented as a `_eliminated` hook in V010.episode whose default reproduces v0.8.

**D49, V010z3** (elimination for registers in formation):

| | Result |
|---|---|
| **R4** | **8/8** (B 0.951–1.0; A kept 0.845–1.0) |
| **R5** | **8/8** |
| **R6** | **4/4** |
| retention | 8/8 |
| G2 | 0.879 (min 0.826) vs 0.891 in D48 |

Per-seed G2 differences run from +0.04 to −0.06, mean −0.012 (SE ≈ 0.012): within seed noise, watched.

**ALL THREE STEPS DONE ON DEV SEEDS 101–108.** These are the tuning seeds. → **D50:** UNTUNED seeds 109–116, all suites
(G1, G2, bandit, chain).

**D50, UNTUNED validation** (V010z3, seeds 109–116; no fix was iterated on these):

| | Untuned result |
|---|---|
| **G1** | **0.981** (min 0.958) |
| **G2** | **0.884** (min 0.833) |
| **R4** | **8/8** (B 0.951–0.986; A kept 0.848–1.04) |
| **R6** | **8/8** (chained 0.75–1.0 vs A-only/B-only 0.15–0.38) |
| retention | 8/8 |
| **R5** | **7/8.** Seed 110 never revised (new 0.0, old 1.0), the D47-106 pattern. Diagnosis D50b/c. |

**D50b/c** (untuned seed 110 never revised). Register 5 holds the old answer, and its CUSUM went 1.10, 1.79, 2.30, 2.71,
3.04, then **reset to 0** when the register was rewarded for the NEW action. Two departures of the code from the gate
that `EvidenceGatedRevision` proves:
- **(a)** ε was re-estimated INSIDE the failure run, so each failure raised ε̂ and shrank the next increment. The
  theorem's increment is constant.
- **(b)** A reward for a DIFFERENT action reset the statistic. With one rewarded action per cue, that reward is evidence
  the remembered action would have failed.

→ **D51, V010z4:**
- ε frozen at the start of each run (pre-run counts), for the reopen, authority and identity statistics.
- An other-action reward adds the increment and supersedes directly at log(1/α).

Hooks `_run_eps` / `_id_eps` reproduce the earlier classes by default. D51 runs bandit + G2 on dev 101–108 and untuned
109–116.

**D51, V010z4** (dev 101–108 + untuned 109–116):

| | dev | untuned |
|---|---|---|
| **R4** | **8/8** | **8/8** |
| **R5** | **8/8** | **8/8** (110 → 0.958 via an other-action-reward grant) |
| retention | 8/8 | 8/8 |
| G2 | 0.879 | 0.884 |

The stable-world gate opened once in 16 G2 runs (seed 109), consistent with the per-window α design; that run's G2 was
unaffected (0.882).

Caveat: the V010z4 fix was motivated by seed 110, so 110 no longer counts as untuned. The fix aligns the code with the
proven gate rather than tuning a value. A registered run needs fresh seeds.

→ **D52:** chain + G1 confirmation with V010z4 on 109–116.

**D52** (chain + G1 with V010z4, 109–116): G1 0.981; R6 8/8. Identical to D50.

**D53, evidence-gate ablation** (V010z4 with α = 1, the canon one-mismatch gate; dev 101–108):

| | candidate | ablation |
|---|---|---|
| G2 | **0.879** | 0.814 |
| paired G2 diff | +0.064 (sd 0.079) | — |
| reopens per stable G2 run | **0** | **6–20** |
| A kept after B (mean) | **0.944** | **0.777** |
| seeds with A kept < 0.80 | 0/8 | **4/8** |
| R5 | — | still mostly passes |

**The evidence gate protects both generalization and R4 retention.** Without it, reopening during B training erodes A.
These are the registered ablation tokens EVIDENCE_GATE_PROTECTS_G2 (≥ +0.02) and EVIDENCE_GATE_PROTECTS_RETENTION
(≥ +0.05), the latter added after D53 (disclosed).

**Registration harness** (`v09/gate_v010.py`, `analyze_v010.py`, `run_v010.py`, `PREREG_V010.md`,
`research_manifest_v010.json`; `learners_v010.py` = byte-identical frozen copy of the dev chain):
- the full smoke (seed 201, `per_cue` 4, all arms and roles) passed;
- the pinned-runtime smoke passed;
- an analysis bug was found in smoke and fixed: counters had been nested inside the chain output, which broke
  `analyze_w1`; they now sit in a top-level `v010_counters` field.

D54 (the candidate's frozen and shuffled controls at full budget) pending.

**D54, the candidate's controls at full budget** (dev 101–104):

| control | A | B | G2 | revision |
|---|---|---|---|---|
| frozen | 0.20–0.24 | 0.19–0.28 | 0.23–0.25 | 0.13–0.33 |
| shuffled | 0.15–0.21 | 0.12–0.42 | ≤ 0.31 | — |

All R2/R4/R5 control margins clear by > 0.5. PREREG priors finalized.

## Lean: `Foundation/Rung0_Substrate/EvidenceGatedScaling.lean` (scaling laws)

Dev, not imported; Mathlib only. All 10 theorems kernel-checked, axioms propext, Classical.choice, Quot.sound.

| Theorem | Content |
|---|---|
| `union_le_card_mul`, `population_gate_le_alpha` | N memories × T windows, each falsely opened with probability ≤ εᵏ (any dependence between memories). P(ANY false reopen) ≤ α once k ≥ log(N·T/α)/log(1/ε). **The evidence needed grows like log(N·T).** |
| `example_trillion_memories` | 10¹² memories × 10⁶ windows, α = ε = 1/100 → **k = 10** consecutive remembered-action failures |
| `overlap_tail` | Hoeffding via Mathlib's sub-Gaussian lemmas: a sum of d independent mean-zero terms in [−1, 1] reaches d·t with probability ≤ exp(−d t²/2). Models the real part of unrelated random-phase overlaps. |
| `capacity_dimension` | P confusable pairs all stay below margin t with probability ≥ 1 − α once d ≥ 2 log(P/α)/t². **Key dimension grows like log N.** |
| `example_trillion_capacity` | 10²⁴ ordered pairs (10¹² memories), α = 1/100, t = 1/2 → **d = 500 sites per key** suffice |
| `leaky_run` | a leaky integrator S ← λS + inc (reset on success) after r failures = inc · Σ_{i<r} λⁱ |
| `leaky_opens_implies_plain` | a leak (0 ≤ λ ≤ 1) only SLOWS the gate, so it inherits the εᵏ ≤ α safety |
| `leaky_never_opens` | if inc/(1 − λ) < h, the gate NEVER opens and the memory is frozen forever |
| `leaky_eventually_opens` | if h < inc/(1 − λ), a long enough run opens it |

**Hardware design rule:** 1 − λ < inc/h, i.e. a time constant τ ≳ Δt·h/inc.

Not covered:
- the modulus (vs real-part) overlap tail;
- settling time and learning across depth;
- substrate realization.

## Registered v0.10 (Work lmw2-4f692e30, seeds 51–55): PRIMARY PASSED; Review 624f9f00 PASS with 4 P2

**Result:** R4, R5, R6 each 5/5; R2, ROBUST_G2 (min 0.833), G2 non-inferior to v0.9.2 (−0.003), GEN_G1/G2 5/5; evidence
gate vs the α = 1 ablation +0.119 G2, +0.175 retention. Bit-reproducible on the pinned runtime; no leakage (dynamic
oracle test).

**The referee's findings, for the next leg:**

1. **Mature memories degrade to the one-mismatch gate (P2-2).** The Laplace ε̂ reaches ≤ 0.01 after ~98 failure-free
   trials, so log(1/ε̂) ≥ log(1/α) and k = 1. A single misrouted failure from a NEW stimulus (B training: a
   non-stationary mix) can reopen a mature memory: seed 54 lost A cue 1 (24/24 → 3/24); seed 52 lost A cue 3.
   `EvidenceGatedRevision`'s per-window α assumes a STATIONARY ε; that assumption fails exactly when the world gains
   new stimuli. Candidate fixes (dev, untested):
   - a minimum run length k ≥ 2 by construction (the increment capped at log(1/α)/2);
   - ε̂ floored by the organism's measured misroute rate (the population rate of failures from presentations whose
     fine identity is not the register's own);
   - evidence attributed only to presentations whose identity matches the memory's stimulus.
2. **R5 "others" is a mean that hides lost relations (P2-1).** Seed 52 passes only at the registered evaluation draw.
   The next prereg should use a per-cue criterion (no unchanged cue drops > X), not the mean.
3. **Attribution (P2-3).** The gate protects G2 and retention, but R5 and R6 also pass without it. R6 depends on the
   read-time hop (hop-off seed 55: 0.74 → 0.33). Hop, merge, elimination and familiar-read ablations were never
   registered.
4. **Restart (P2-4).** R5's restore covers organism state only; learner tables persist in-process. A real
   process-restart test (R3 / LMHYP-0009) needs the learner state serialized with the organism. R5 also never sleeps
   after revision, and post-revision sleep degrades other cues on some seeds.
5. **P3:**
   - Derived thresholds embed W1 constants (κ, f, d), so they are W1-derived, not universal.
   - Storage accounting and the substrate ledger are stale. The ledger should add merge, elimination and the familiar
     read as scaffolds: 11, not 8.
