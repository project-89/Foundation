<!-- Prior-art sweep for DESIGN 11.215 (workflow wf_1ca7cce8-b82, .claude/workflows/prior-art-sweep.js: 4 Sonnet searchers, 4 verifiers, 1 synthesizer; run 2026-11-08 19:47-21:04, before the preregistration was frozen). Counts: {'found': 75, 'kept': 75, 'refuted': 0}. -->

# PRIOR_ART: answer homeostasis, the closure arm for stage 2 (d1215; arm FCXP0KH = FCXP0K + answer_bound 2.0)

Prepared 2026-11-08 from a four-modality sweep (lean, ledger, experiments, parent) of 75 items. Written against `/Users/parzival/workspace/foundation-organism`, branch claude/organism, HEAD 49002eb17 (the sweeps started at 0b69f2c53). Files read for this write-up: `experiments/lm_core/organism/studies/d1215_homeostasis/DESIGN_ARM.md`, `Foundation/Rung0_Substrate/MouthCapture.lean`, and `experiments/lm_core/nursery_gate_v0/v15/DESIGN.md` lines 20952-21380 (end of file).

Conventions:
- Paths are relative to the foundation-organism root unless prefixed `parent/`, which means `/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice`.
- `LM/` = `experiments/lm_core/`; `NG/` = `LM/nursery_gate_v0/`; `org/` = `LM/organism/`; `R0/` = `Foundation/Rung0_Substrate/`; `D:n` = `NG/v15/DESIGN.md` line n.
- IDs: LN lean, LD ledger, EX experiments, PA parent. Every ID appears in §3-§6; merged entries list all their IDs.
- Tags: [C] confirmed by the verifier. [N] narrowed; the correction given replaces the searcher's wording. [U] not independently verified (the searcher's claim, status as reported).
- The parenthesis after a path is the item's own status.

## 1. Verdict first

- **No duplicate exists. The nearest item is the experiment's own precursor.**
  - No preregistration, intake item, hypothesis, claim, Decision, Review, git ref or parent-repo document proposed or tested an active per-unit bound on answer or mouth couplings before DESIGN 11.214's C1 and C2 (LD16 [N], EX1 [C]).
  - C1 was an experiment-imposed block-norm-3 cap from the P160 pickle, on one path (evaluation 0.8099 to 0.9974, `D:21160-21196`). C2 (the same cap from a fresh organism, `D:21198-21219`) has no recorded result.
  - "Homeostat" elsewhere in the program means a phase or operating-point controller, a different object (LD16, PA17).
- **The mechanism and the read certificate are well supported. "Derived, not tuned" is not yet an independent result.**
  - MouthCapture's per-unit certificate is kernel-proven (LN1 [C]). Nothing in the write or in body.py's rules bounds answer columns except ENTRY_CAP, which binds only near column 48 = 24 κ (LN5/LD3 [N]).
  - κ=2.0 sits about 2% inside the sufficient condition (4 + 2·12 = 28 against 28.55-28.59).
  - Its inputs are C1's measurements, and the key-current bound comes from the as-built pickle. About 5% of C1's own recalls already fall below the certified winner power (LN2 [N]).
  - MouthCapture (18:16) followed C1's reading (17:50), so κ retrodicts C1 (`D:21160`, `D:21221`; `org/organism.py:935`; LD8 [U]).
  - Smoke 1 at D4 already shows filler key currents up to 5.48 and a 5%-quantile winner power of 6.33 (`D:21367-21376`).
- **Physics and closure is the open question the prior art does not settle.**
  - The program draws the line by where a rule lives. A per-unit law inside the dynamics (the keys' Hebbian trace) and the context gain were accepted as physics. Harness-side post-write projections (v14 B14, L03, `keys.update_key`) are SCAFFOLD (LD2/EX4 [N], LD5/EX5 [N], EX3 [N]).
  - answer_bound as built is a harness-side rescale at the end of `_write` (`org/organism.py:3959-3976`). It is primary by C1's knock-out logic, so a "computed" ruling leaves stage 2 earned-not-closed (`D:10353-10372`).
  - `D:21302-21303` still names ENTRY_CAP as the physical analogue (SCAFFOLD per B14). `org/organism.py:922-935` and `DESIGN_ARM.md:3-5` already dropped it.
- **No measurement shows that bounding strong answers hurts, or spares, revision, the Gate's rungs or K=32.**
  - The nearest negative results concern changing who the outcome reaches. lit_routed and race scored 0.245-0.797 against XPSR 0.729-0.852 at D16 (LD1/EX2 [N]).
  - Others concern quieting frequent items. d373 failed K=32 on 0 of 4 seeds, and the learned write gate failed R5 on seed 106 (LD10/EX14, LD18/EX12 [U]). None bounds an upper tail.
  - C1 ran only from P160. A from-scratch sibling-search flood has not yet been measured on the FCX base (C2 is running).
- **The certificate holds fillers out of the lit state, not out of influence, and it does not by itself certify stage 2.**
  - The sub-threshold loop is "bounded, not solved". A per-unit bound is silent on the sum over the slots the mouth hears (LN2 [N], EX8 [N]).
  - q=1 certifies at most 0.857 at n_W=8 under as_built_certificate, against C1's 0.997 (LN4 [N]).
  - The arm also changes ε(D), so the as-built ladder's fitted β and P_c cannot be carried to FCXP0KH.
- **Nothing forbids the arm. Prior art reshapes it.**
  - The two forbids-class Lean results exclude alternative readings only: one-way answer coupling (LN10 [N]) and the exact cap as a time slice of the flow (LN9 [N]).
  - The program's own earlier fix for the same pile-up on the bell bank was a relaxing (soft-ceiling) write, not a hard cap (LN6 [C], LD4 [N], EX6 [N]). That form is LEDGER-listed physics and DESIGN_ARM does not consider it.

## 2. Scope searched

**Counts.** 75 items: 4 confirmed, 20 narrowed, 51 not verified, **0 refuted**. By modality (confirmed/narrowed/not verified):

| Modality | Items | Confirmed | Narrowed | Not verified |
|---|---|---|---|---|
| lean | 19 | 2 | 8 | 9 |
| ledger | 19 | 0 | 6 | 13 |
| experiments | 20 | 2 | 6 | 12 |
| parent | 17 | 0 | 0 | 17 |

"Not verified" means the verifier did not check the item, not that it failed. All four sweeps were read-only; nothing was committed or checked out. No modality covered external literature (neuroscience, ML weight-norm or max-norm work).

**lean** (HEAD 0b69f2c53; Lean files dated 2026-07-05 to 2026-11-08)
- Covered:
  - All 382 `.lean` files under `Foundation/` (370 Rung0_Substrate, 7 Rung2_Matter_3D, 1 Rung1_EM_2D, 2 Upstream, Meta.lean, FrozenRootFlags.lean), first five header lines of each (2,260 lines).
  - Module docstrings and declaration lists of about 45 files: MouthCapture, DepthLaw, AnswerChain, RaceOrderCertificate, SnapshotEvaluation, AnswerBalance, EPWriteGrowth, PhysicalCommit, BoundedPhaseBank, SoftCeilingBank, HeavyReadIn, SpineStuartLandau, SpineRead, SpineCoercivity, GapBonds, GapClearance, HebbianTrace, TraceMaturity, RowAveraging, HomeDilution, FamiliarityGate, ReafferentCut, ModeDamping, ReciprocalBackAction, Cancellation, NormalizationFlowObstruction, ContextGain, DrivenLighting, RaceLead, RaceCrossing, AdlerRelaxation, ExplorationHeat, ProjectedAscent, CLR, Spine, StrikeDepression, DepressedReading, GatedWriteReading, RecurrenceSilence, CoherenceSelection, Mouth, Growth and others.
  - Grep of all Foundation Lean for about 60 terms (homeostat, synaptic scaling, ENTRY_CAP, saturat, Oja, budget, filler, capture, weaken, cap/clip/clamp, rescal, regulariz, divisive, lateral inhib, hermitian, revis and others).
  - `generated/registry.yaml` (1444 nodes; all cited declarations kind=proven, standard axioms, sorry=false).
  - `generated/living_mind_inventory.json`, `program_status.md`, `living_mind_status.md`, `program/claims/LM-HOMEOSTAT-MULTIPHASE.json`.
  - `git grep` over every local and remote ref (hits: a HebbianTrace receipt string and MouthCapture only).
  - 'CoherencePartition', 'CLRBondCollapse', 'union_deficit' and 'cotenant' (named in project notes of 2026-10-19) are absent from the tree, registry and history.
- Not covered:
  - DESIGN.md beyond cited passages, LEDGER rulings beyond quoted tables, Decision logs, intake and Python code (other modalities).
  - No `lake` run and no proof recheck by the searcher. The verifier recompiled MouthCapture with Lean v4.31.0-rc1 and ran #print axioms on 7 declarations.
  - Not every proof body; the older snapshot in the session cwd (`coherence_lattice/foundation`, branch agent/explore-main); git history of non-Lean files.
- Absence findings: no declaration for answer_ge_of_writes; no vector-column cap lemma (now superseded by the experiment's own post-sweep `AnswerHomeostasis.lean`); no theorem for aggregate sub-threshold loop stability or projected EP writes; no root for a coupling-norm cap; no link from hold-out to AnswerChain's slip.
- "My arithmetic" numbers (slack 28 vs 28.59, per-slot push 2.1, column bound 48, q=1 ceilings) are derived, not results.

**ledger** (HEAD 0b69f2c53; D read to line 21273; sources 2026-06 to 2026-11-08)
- Covered:
  - `docs/*.md` (275 entries, recursive incl. intake and reviews) by keyword families: homeostat*, synaptic scal*, heterosynaptic, divisive/normaliz*, weight decay/leak, K_max/clip/cap/ceiling/saturat*, runaway, capture/dominat*, coupling budget/fan-in, Oja, resource/depress*.
  - Section or full reads of CONTENT_K_ENERGY_THEORY, LEAN_ATLAS_2026-11-07, LEAN_TO_ORGANISM_EDGES, LM_HELLO V3 precheck and V4 prereg, EDGE_LAW_PINNING and L2_ATTRACTOR_THEOREM headers, docs/reviews.
  - `LM/intake` (5 md, 4 json), `LM/protocols` (grep of 29), `LM/hypotheses` (46 titles; 0001, 0010, 0030, 0031 read).
  - `LM/reconciliation/v2_receipts` (261 work directories, 583 md ranked by term counts; v0.3, V092, W1 Decisions and Reviews read).
  - `program/` (31 claims, living_mind.json HOMEOSTAT organ, evidence.json LMEV-0044..0046, research_backlog 58 records regex-scanned).
  - Because the brief named them: D sections 7.2, 9.17/9.20, 11.46/11.48, 11.61-11.62, 11.67-11.68, 11.73-11.77, 11.93-11.96, 11.102/11.109, 11.142, 11.146-11.147, 11.173-11.175, 11.197, 11.207, 11.213, 11.214; `NG/v15/OSCILLATORY_BIOLOGY.md`; `org/LEDGER.md`, body.py, keys.py, filing.py, dynamics.py, organism.py; `org/studies/d1213_law`; `NG/v14/MECHANISMS_V014q3k.md` L02/L03/L07; `NG/w1` README and PRIOR_ART_W1_POSTREG; `NG/two_system/PRIOR_ART.md`.
- Not covered:
  - D outside those sections (keyword hits only); `NG` v08-v14 beyond grep hits; the other ~360 Lean files (atlas rows only).
  - The parent repo and the all-ref heap (the LMHYP-0030 summary at ed7e0945 was seen only via `NG/two_system/PRIOR_ART.md:53`).
  - foundation-runs scratch outputs; C2's result.
  - Any measured answer-norm distribution for Gate or K=32 organisms.
- Two inferences are the searcher's: sibling-search flood risk (LD1) and the ENTRY_CAP entry-size arithmetic (LD19).

**experiments** (branch claude/organism, HEAD 0b9eb6e69 plus 45654cdfa as recorded)
- Covered:
  - The three named files (D 20128-21273).
  - D sections 11.18, 11.54, 11.61-11.62, 11.67-11.68, 11.73-11.77, 11.79-11.84, 11.96, 11.102-11.104, 11.109, 11.116-11.117, 11.142, 11.144, 11.152-11.160, 11.172-11.176, 11.195-11.196, 11.207, 11.212-11.214, plus keyword greps.
  - `org/`: LEDGER, README, RESULTS, body.py, organism.py (_write, _bound_answers, learn_toward, weaken_answer, _reafferent_cut, _gain_write), keys.py, filing.py, dynamics.py, substrate.py, scale/REPORT.md and THRESHOLDS.md, studies d1213_law, d280, d373, d385.
  - `NG`: v03 REPORT, v04, v05 learners and diagnostics README, v09 DERIVATION_MAP, v14 MECHANISMS, v15 OSCILLATORY_BIOLOGY, lean_correspondence rows, lab/web/learn/07-clr.md.
  - `LM/audit` (the all-ref audit of 2026-08-06, grep), hypotheses titles, intake (grep), research_backlog (grep).
  - git, all refs: `git log --all --grep` for about 60 terms; `-S` for ENTRY_CAP, entry_cap, T_ROW_CAP, ANSWER_WEAKENING, answer_bound, anscap; 388 refs.
  - Off-main content: codex/nursery-ep-metaplastic-lineage-v2, codex/living-mind-grounded-operator, claude/driven-lattice (SYNTHESIS grep).
  - Commit lists only: claude/organism-speed, claude/meter-m, agent/alpha-readout.
  - foundation-runs d1213, d1215 and the session d1214 scratchpad.
- Not covered:
  - Lean beyond the headers of 12 files.
  - `docs/` and the parent repo (only CONTENT_K_ENERGY_THEORY lines 112-135).
  - Other worktrees (foundation-main, foundation-lean-integrate*, foundation-speed, foundation-v08); most foundation-runs logs.
  - No answer-norm distribution exists for Gate or K=32 runs; C2 had not finished; the all-ref audit predates the v0.15 organism line.

**parent** (`parent/`, HEAD c87e616d3; files 2025-10 to 2026-09)
- Covered:
  - ripgrep over *.md *.py *.rs *.txt *.yaml *.yml *.tex *.lean *.sh *.jsonl *.toml (≤8 MB; build and venv dirs excluded) in `docs/`, `papers/current/`, `journal/`, `experiments/` (incl. protein_folding), `lattice_engine/src/`, `coherence-lattice-compression/docs/` (analysis/ 498 files).
  - Terms: ENTRY_CAP, answer_bound, anscap, homeostasis, synaptic scaling, Oja, max-norm, clamp/clip/saturat*, K_max, K-budget, renormali*, starv*, WTA, BCM, heterosynaptic, metaplast*, filler/stopword/dominat*, mouth, runaway, capture, LIVING_ERODES, NULL-BROADCAST, A_bound, HOMEOSTAT and others.
  - Targeted reads: LIVING_MIND_THREAD.md, HANDOFF_V13B_DIVERGENCE_2026_05_18.md, research_registry/, lattice_engine/docs/canon, journal and scripts, foundation-alpha-readout/, three docs of the adjacent worktree `fable-geometric-transfer`.
- Not covered:
  - `foundation/` (decoy checkout) and wt-* worktrees.
  - foundation-organism's LEDGER, DESIGN 11.102/11.173/11.174/11.207, body.py ENTRY_CAP, Gate and K=32 results and the Lean proofs (no organism-specific material exists in this modality).
  - coherence-lattice-compression scripts/ and artifacts/; protein_folding scripts 13-51 and reports other than 12/21/22.
  - lattice_engine/src only grepped and sampled; PDFs and binaries.
- Caveats: no parent item carries a Foundation Decision, so "measured_unadjudicated" is the parent repo's own label. The K-budget lineage (PA1, PA2, PA8) is single-seed protein-folding work. The LIVING_ERODES radial re-test comes from an adjacent worktree (re-implementation or scratch).

**Post-sweep changes (not swept).**
- The working tree moved after the sweeps (HEAD 49002eb17, committed 20:31). D now has 11.215 entries at `D:21275-21380`: Michael's decision, the rule, Lean AnswerHomeostasis, the twin, smoke 1.
- New files: `R0/AnswerHomeostasis.lean` (0f329b0bb) and `org/studies/d1215_homeostasis/{judge_1215.py, read_cert.py, horizon_chain.py}`. `max_answer_column` is recorded at `org/studies/d1213_law/run_probe.py:108,260,307`.
- I read these for this write-up but did not sweep them for prior art.

## 3. Results that prove / disprove / clarify / limit the question

### Proves

- **LN1** [C] `R0/MouthCapture.lean:97` column_capped_held_out, `:183` capped_slot_held_out_by_winner, `:248` organism_held_out, `:224` organism_capture, `:211` rank_one_lights, `:72,:86` mouthDrive_norm_le(_column) (lean_proven; axioms propext, Classical.choice, Quot.sound; recompiled by the verifier, no sorry; registry block now `generated/registry.yaml` l.3686-3757).
  - Through the Hermitian answer block the mouth drives slot unit k by at most column norm × mouth norm.
  - A unit under inhibition I>1/4 whose own column norm is ≤κ stays ≤ r_th=0.5257 in every steady state whenever Hk+κM ≤ r_th·I. With one lit winner of power P, I=8(P−LIT).
  - organism_held_out takes κ=2, P≥7.35, M≤12, Hk≤4. organism_capture says the as-built filler (column 8, mouth overlap 7) lights against any winner of power ≤10.
  - rank_one_lights says a rank-one answer's drive grows with its norm without bound, so no fixed inhibition holds out an unbounded answer. No training-length or depth term appears.
  - It is a sufficient condition for "capped slots stay unlit", not a theorem that the read is then correct. DrivenLighting.held_out_below is the same law with the cue's drive in place of the mouth's.
- **EX1** [C] `D:21160-21196` (C1 reading; measured_unadjudicated). The only direct measurement of the mechanism, on one path (details and differences in §5).

### Disproves

None. 0 of 75 items refutes the premise or the design. Two forbids-class results restrict alternatives (§6).

### Clarifies

- **LN3** [N] `R0/AnswerChain.lean:150,165,188,212,233,259`; `R0/RaceOrderCertificate.lean:93`; `R0/DepthLaw.lean:127-129` (lean_proven).
  - DepthLaw takes the answer quality q as a measured constant (H4). AnswerChain gives it dynamics: with slip e and persistence w the share relaxes to q*=(1−w)/(1−w+e), and the slip moves q* (1−w)/e times as much as persistence.
  - The share is bounded below by q*(ē,w̄) when every slip is ≤ē (chain_ge_const, chain_eventually_ge). order_certificate_chain gives accuracy ≥ q̄·(P(lead) − n_W·Φ(−ρ)).
  - At the ladder's worst late rates (e≤3/20, w≤41/100) q*=59/74=0.797, not the 0.9 that DepthLaw.as_built_certificate assumes.
  - **Correction:** the chain has two parameters and nothing shows w unchanged. The arm also changes ε(D) (C1 training share 0.8275→0.9909), so "the arm moves exactly one link, the slip" is unsupported.
  - chain_ge_const gives the constant chain's trajectory q*+(q0−q*)(w̄−ē)^n, so the bound is ≥q*(ē,w̄) only eventually. Its hypotheses are deterministic sequences, not an empirical slip frequency from one window or path.
  - AnswerChain SCOPE: rates "given, not derived"; Markov order 1 assumed; P(wrong|two wrong) exceeds P(wrong|right,wrong) by about 0.10. The "lift by q̄/0.9" form belongs to as_built_certificate, which RaceOrderCertificate calls vacuous at the ladder's constants.
- **LN5 + LD3** [N] `R0/AnswerBalance.lean:79` protected_grows, `:62` iterate_le_max, ceiling_antitone, dirCut_spares_orthogonal; `R0/EPWriteGrowth.lean:145` and header; `R0/PhysicalCommit.lean` header; `D:8414` (11.75), `D:8622-8650` (11.77); `org/body.py:99,157,283-310` (lean_proven).
  - With no failure cut an answer gains D every cycle without bound ("until the coupling cap stops it"). An answer cut each cycle never exceeds max(start, qD/(1−q)).
  - 11.75 removed the cut at confidence ≥0.4 and 11.77's directional cut spares right answers further. Fillers, rewarded for the same action at every presentation, therefore sit at q=1. Their growth (blocks 5-11.6 against about 1 for targets) follows from the write law plus a cap that does not bind.
  - **Correction:**
    - (1) The sweeper's "20-30 writes to the cap, so the cap may act rarely on the Gate" is wrong. act=|c^H v|/4 with |c|=4 equals the Frobenius norm of the block, so block norm ≈ act, not 4·act. κ=2.0 (block 2.83) is about 5× the 0.554 reached after 12 writes.
    - That curve is the v0.15 learner (16 outputs, η 0.05), not the organism, and no source extrapolates it past 12 writes. Organism data go the other way: filler block norms are already median 4.05 at P32 (`D:20978`). The Gate has no data.
    - (2) "Writes slow but do NOT saturate" is a 12-write reduced simulation, so "no equilibrium for protected answers" means no theorem.
    - (3) ENTRY_CAP=6 per entry binds near column 6√64=48 (=24κ); a rank-one 11.59 block on two units over 64 mouth units has entries ≈1.02.
    - (4) "Target homes carry the AnswerBalance ceiling" is in no source: they "did not have to grow (median 1.08 at P256)" (`D:21183`), and a home at confidence ≥0.4 gets no cut. κ=2 spares them because their measured max block norms are 1.94 and 2.14 (column ≈1.4-1.5, `D:21174`).
    - (5) "Designed consequence of protection" is partial: `D:20986-20988` attributes the jump from about 4-5 to 7-8 between P128 and P176 to lit fillers absorbing the targets' rewarded writes (a positive loop).
    - (6) The organism package has no commit bit (0 hits for 'commit' in organism.py, body.py, dynamics.py, filing.py, keys.py, gate.py, substrate.py), so PhysicalCommit's stop-writing rule does not apply.
- **LN7** [N] `R0/SpineStuartLandau.lean:1552,1568` cart_capOsc, capState_withinCapacity (root .spine); `Foundation/Meta.lean:35-50`; `R0/SpineRead.lean:253` (.controller), `:241` (.mathematics); `R0/FamiliarityGate.lean:70` (.unrooted); `R0/ReafferentCut.lean:127,175` (.unrooted) (lean_proven).
  - The only rooted radial-rescale cap in the spine is the amplitude clip (w→w·A/|w|). The file excludes the EP rule and complex Hermitian couplings.
  - Coupling-side rescales are classed lower: failure depression is .controller, and the key writer's per-row rescale to norm 1.2 is .unrooted.
  - No node roots a coupling-norm cap or a per-unit total-coupling budget. The program's template for making a computed update physical is ReafferentCut: the body measures it as a local product of the two ends' states with no stored copy.
  - **Correction:** the SU(2) retraction normalize(q+hF) (.rooted) is another rooted radial rescale, a normalization not a cap. The .unrooted flag sits on the familiarity-threshold lemma, which imports crm_key's 1.2 row norm as a receipt.
  - Lean root flags and mechanism classes are separate axes (v14: the depression L02 is BROADCAST; the amplitude clip B08 and the |C|≤6 projection B14 are SCAFFOLD). "Not yet" answers the Lean-flag question only; the LEDGER line is in LD2/EX4.
- **LN8** [N] `R0/RowAveraging.lean:115,200,225`; `R0/HebbianTrace.lean:105` direction_shift_le; `R0/TraceMaturity.lean` (lean_proven).
  - A fixed-step row has resting SNR s²(2−η)/(ησ²) whatever the training and follows a changed target within a couple of writes. An averaging row stays at least as close to the old target while m≤n new readings (11.146: averaging rows kept re-recruiting slots).
  - For hearings added to an accumulating trace, one foreign write moves the direction by ≤2|f|/|T|.
  - **Correction:** both RowAveraging rows are convex combinations of readings, so neither norm grows (the "bounded-norm / growing-norm" glosses are wrong). They differ in step schedule and so in inertia; the growing-norm object is HebbianTrace's additive trace.
  - These lemmas bear on a column cap only by analogy. Both "bounding hurts revision" and "the cap speeds revision" are hypotheses; no Lean result or measurement of revision under a norm cap exists (read at R5 and A12).
- **LN14 + LD19 + EX15** [U] `R0/GapBonds.lean` header l.9, `:78`, `:108`; `R0/SpineCoercivity.lean:316` body_bounded_below; `D:50`, `D:53-70` (d115), `D:2290-2312` (9.17); `org/body.py:99,157,283-314`; `NG/lean_correspondence/G4_body_ep/rows_CenteredEPRefinesTwoSlotProtectedUpdate.json`; `org/scale/kernel.py:624-632`; `NG/v15/derive_selfmoving.py:766`; `D:15591-15632` (lean_proven / code_only).
  - Couplings are capped per entry (ENTRY_CAP=6.0) but the within-register block is not bounded as a whole. body_bounded_below proves the energy is bounded below for every C, so "T_ROW_CAP is not a legality condition; it is the clip-avoidance condition" (9.17).
  - body.py's "keeps the dynamics bounded no matter what learning does" is supported by Lean only for the energy's lower bound.
  - ENTRY_CAP has never been active in a trained organism: the correspondence audit had to force η=100 to make it bind. The 1.61-1.82 "answer strengths" of 11.46-11.48 are width-16 block norms; trained vocabulary answers are about 0.07 per coupling, a column of about 0.56-0.76 (`kernel.py:629-630`).
  - Late growth was met only numerically (recall/EP peaks 3.66-3.68 against an explicit-step escape at 3.83, DEPTH 4 seed 108), cured by drift_step "rate", not by bounding C.
  - Bearing: "the same as ENTRY_CAP at the level of the unit" understates the difference, since κ=2.0 is the first bound at the relevant scale. Label the answer bound a read-certificate condition, not a legality condition.
  - The arm leaves inner-register bonds unbounded (a lit latch survives the gap iff λ≥D−e_h−1/4, 7.95 at depth 8). Scaling C[mouth,k] down can only lower the Gershgorin constants of SpineCoercivity.pair_lower, so coercivity is not at risk.
- **LD2 + EX4** [N] `org/LEDGER.md:3-22`, `:36`, `:71`, `:123`, `:126-127`; `D:10353-10401` (11.102), `D:6681-6690` (11.54), `D:11111-11122` (11.109), `D:20141-20142` (11.213); `NG/v14/MECHANISMS_V014q3k.md:413-419` (B14), `:435-440` (L02), `:442-450` (L03), `:481` (L07); `LM/reconciliation/v2_receipts/lmw2-2d52135324546602c1ecabd529b9907a/V092_TOY_DECISION.md:39`; `NG/v15/OSCILLATORY_BIOLOGY.md:197`; `org/studies/d1213_law/judge_c6k.py:30-42` (measured_adjudicated / design_only).
  - No ruling names a saturating post-write rescale. Criteria on record:
    - A global scalar that sets a mode is legitimate; an item-specific decision is not (11.54, Lesson 6).
    - The computer "makes no decision about a particular memory" (11.102).
    - Failure depression is "physics (a local law)" while per-slot consistency scaling from a record is "computed" (11.102 table).
  - Michael confirmed on 2026-10-27 (11.109) that broadcasts count, that closure covers what a stage adds or reuses, and that the context gain is physics although implemented as "a per-slot multiplier set at onset".
  - Counter-precedents: B14 (post-write projection with the |C|≤6 cap) is SCAFFOLD. L02 is BROADCAST although implemented as a block edit. L03 and L07 are SCAFFOLD, with "norm homeostasis" and "heterosynaptic depression" named as their physical counterparts. V092 P2-4 narrowed "physical" to body-measured drives.
  - **Correction:**
    - (1) LEDGER.md did not move the key out of "computed": the keys row stays in the Computed table (l.71, "Keys DONE ... Maturity: IN TEST").
    - (2) A computed primary leaves the stage open ("a stage that is earned but rests on a computed mechanism stays open"). "A labelled option outside the claimed configuration" is the fate of a non-primary. By C1's knock-out logic answer_bound is primary, so a "computed" ruling means earned-not-closed, not parked.
    - (3) Closer in-repo analogues exist: `organism.weaken_answer` (LEDGER l.127) is a numpy multiplicative scaling of C[mouth,units] and its mirror (`org/organism.py:2477-2483`); 11.39 called the key writer a HARNESS rule and 11.102 reclassed failure depression as physics; `org/keys.py:96` calls the harness-side key rescale "computed by the organism's bookkeeping, not a physical process".
    - (4) L03, L07, B14 and V092 classify other organisms. B14's SCAFFOLD label covers the whole projection (mask + symmetrisation + cap + zero diagonal), from a static reading only.
    - (5) `judge_c6k.py` would pass a run carrying answer_bound with no ruling. `judge_c6h.py` now requires answer_bound 2.0; there is still no recorded ruling.
    - LEDGER.md:36 lists `organism._write` under Physics (storage in the couplings) and names no post-write rescale.
- **LD5 + EX5** [N] `D:7720-7770` (11.62; canon search `D:7727-7729`), `D:530`, `D:8071-8105` (d283), `D:3484-3488`; `org/keys.py:84-100,129-165`; `org/studies/d280_selection_scale/results/d283fresh/claims_d283.txt`; `R0/HebbianTrace.lean`; `org/dynamics.py` step 6 (measured_adjudicated).
  - A per-unit normalization was built, preregistered and passed once, for keys. The Hebbian trace holds each unit's key at standard length (keys.py: "heterosynaptic scaling: a unit's total key strength is held fixed") and learned 96 cues at 0.970 against computed 0.980 on fresh seeds 289-296 (C4 −0.010 vs −0.02; C1-C3 8/8).
  - The canon search (2026-10-24) recorded Oja-type recruitment "ran away on all hidden units in v0.5 diag3" and "synaptic scaling of keys by S(1)/S(n)" as "mixed, not adopted".
  - **Correction:**
    - (1) The precedent is a law inside the dynamics (step 6 renormalizes every lit unit's key row each step; plasticity switch is a broadcast). Its harness-side form (`keys.update_key`) is labelled "computed". answer_bound as built is the second kind, so the precedent supports the physics reading only if the bound moves into the dynamics' own step.
    - (2) "Context rows at |W|≤1" does not hold for FCXP0K: its row_rule is "delta" and `_gain_write` has no length cap (`org/organism.py:3296`). "Answers alone are unbounded" ignores ENTRY_CAP.
    - (3) "Ruled physics" is DESIGN's own entry (`D:8096`), not a Michael ruling; scope is tuning='hebbian' at 448 registers.
    - (4) d283 compares two per-unit-normalized keys (the computed `update_key` also rescales rows), at 96 random cues, keys only. There is no normalized-vs-unnormalized control.
    - (5) "Energy-legal" is DESIGN's argument. CONTENT_K_ENERGY_THEORY covers only row-softmax routing, and HebbianTrace.lean says nothing about the budget's legality.
    - (6) d132 is an earlier U3-era experiment, not d283's predecessor; the S(1)/S(n) verdict is a one-line "mixed, not adopted" with no numbers.
    - (7) It is a divisive renormalization of an accumulating trace every step, on sensory columns only, not a threshold clip after a write.
- **EX7** [C] `D:17323-17327`, `D:17562-17575`, `D:17592-17597`, `D:17647-17672` (11.196); `org/dynamics.py:1003-1013` (measured_unadjudicated).
  - In trained FCXP0 organisms the quiet registers' push on the mouth through their answers is 12% of the mouth's coupling push at 128 registers and 16% at 256 (up to 60%), after only 24 and 8 training trials.
  - Removing the quiet units' whole exchange with the mouth from the fast path made 32-back learning higher than exact on 6 of 7 seeds (742-748, mean +0.128), with K=32 intact (701: 0.992, 702: 0.977).
  - A frozen per-piece push cost 0.24 on seed 741 (−0.127 over eight seeds); a live loop −0.115. The exact path itself moves 0.205 between two noise streams on 741 (0.066 on average). Verdict: "no treatment tried is faithful at 32 back".
  - Bearing: quiet-register leakage costs 32-back accuracy before late erosion (runs only to P96), so FCXP0KH's gain over FCXP0K at P24-P160 need not credit the late-erosion cure alone.
  - Scope limits (verifier): d385's L32 arm in the 64-item world; one noise stream per seed; the ablation deletes the whole quiet exchange, a far stronger perturbation than a cap at 2.0. Direction only.
- **LD7** [U] `D:7597-7660` (11.61), `D:5736-5775` (11.46), `D:5996-6003` (11.48), `D:8622-8650` (11.77); `org/LEDGER.md` findings 1 and 8; `NG/v15/OSCILLATORY_BIOLOGY.md:91-110`, `:285`; `org/dynamics.py:1353-1355` (measured_unadjudicated). The mouth-register Hermitian back-drive was recorded five times before 11.214, each time remedied by something other than a bound on answer size:
  - Finding 1: with the mouth connected, the last winner ends the gap still lit in 94%.
  - 11.46/11.48: self-exciting loops through the Hermitian answer couplings, remedied by encoding mode.
  - 11.61: register→sensory echo, remedied by a broadcast one-sided feedback gate.
  - 11.77: strong-answer registers outvote empty ones (answers of size 1.8 took 43 of 82 and 59 of 92 failures), remedied by the directional failure write.
  - Lesson 2/d238: losers' linear response leaks through output bonds, remedied by lateral inhibition λ*=4.
  - The recall needs the mouth-register coupling and the mouth gate scales both halves (only in encoding mode), so a bound is the first remedy aimed at the recall. 11.77's capture occurs at answer size 1.8, below κ=2.0 and so not addressed.
- **LD13** [U] `NG/w1/artifacts/dev_w1/README.md:75-100`; `NG/w1/PRIOR_ART_W1_POSTREG.md:77`; `LM/hypotheses/LMHYP-0030.json`, `LMHYP-0031.json`; `NG/two_system/PRIOR_ART.md:53` (measured_unadjudicated).
  - Heterosynaptic pruning of the triadic organ T (per-row soft threshold, then cap) took G2 held-out from 0.00-0.03 to 0.56 and is "load-bearing, not optional". Absolute thresholds were knife-edge (held-out 0.47/0.52/0.39).
  - LMHYP-0030's metaplastic hardness field is a sealed calibration-negative (new-association fidelity 0.92→0.03 as α rises 0→64; off-main, not re-verified).
  - Bearing: a per-unit relative depression can be necessary; over-strong limiters cost new learning dose-dependently. κ is absolute, so re-derive per ladder cell.
- **LD17** [U] `docs/LM_HELLO_V3_PRECHECKA_RESULTS_2026-07-18.md:121-157`; `docs/LM_HELLO_V4_PREREG_2026-07-19.md:32` (measured_adjudicated). An unregularized delta-rule mouth let max|u| grow 0.75→3.5→108→165→226 over epochs 0/5/10/15/39 with "no sign of leveling off". The V4 prereg adopts bounded (ridge) updates. An earlier instance of unbounded answer-side growth in a different architecture; there is no evidence there on what a bound costs.
- **LD18 + EX12** [U] `D:8008-8040` (11.68), `D:7848-7850` (11.63), `D:8323-8432` (11.73-11.75), `D:11583-11636` (11.116) (measured_unadjudicated).
  - No result measures a bound on answer couplings, so none shows one hurting revision, the Gate's rungs or K=32.
  - Strong side: a halved learned answer still decides the read until about six halvings, and clearing the answer when the evidence gate opens is the first lever that moves revision on every seed (10-trial new-rule 0.00/0.38/0.12/0.00 → 0.25/1.00/0.33/0.21).
  - Weak side: worn-down answers (0.34-0.80) settle 2-5× slower; weak right answers under failure cuts are trapped at 40-60% success; a size-keyed criterion broke learning (11.73; R2 failed on 9 of 16 seeds when answers still being learned were halved).
  - At K=32 an unintended halving at failed splits was fixed and the collapse persisted ("halving was not the cause", 11.116).
  - A ceiling touching only columns ≥2.0 acts on the strong side, so the record predicts no cost. The weak-side numbers mark what κ must not approach.
- **EX11** [U] `D:8622-8650`, `D:8747-8775` (11.79), `D:8924-8940`, `D:9012-9060` (measured_unadjudicated). The leak channel and unbounded-growth premise predate 11.214. Other cues' quiet registers each push the mouth 0.2-0.3 along their own answer, and "the failure write cannot remove the leak (it acts on lit registers)". The fixes were a directional cut, exploration heat and an avoidance coupling, never bounding answers.
- **PA5** [U] `parent/coherence-lattice-compression/docs/analysis/ENDOGENOUS_BOW_R1_2026-07-23.md:45-58`; `BOW_DRIVE_LEAN_INTAKE_2026-07-22.md:141-170`; `parent/LIVING_MIND_THREAD.md:112,121` (measured_unadjudicated, dev-tier).
  - In the K-native Hebbian medium the CLR homeostat is exactly radial (cos(K_t,K_0)=1.000000000000), a norm homeostat and not a forgetting operator.
  - Passive decay keeps direction yet recall falls 0.727→0.375. A content-free norm-only rescale restores 0.657 (= oracle), and renormalizing to ‖K_0‖ restores frozen accuracy in 6/6 seeds.
  - The program's Lean intake files "scalar rescale preserves direction, cos(κK,K)=1" as the triviality trap. "Direction kept, strength saturates" is true by construction and is not evidence the read survives. Substrate differs (24-site XY lattice).
- **PA9** [U] `parent/research_registry/FOUNDATION_INTAKE_LEDGER_2026-08-17.md:304-309` (F-18; hypothesis_open). Unproved lemma candidate: EMA Hebbian storage loses a pattern written k writes ago as (1−η)^k. The sweeper's own algebra (not a repo result) says a pinned column keeps rotating toward the newest write at a rate bounded below (atan(δ/κ) per orthogonal write of size δ), while an uncapped column's rotation shrinks like δ/‖column‖. So the cap should speed revision of over-trained slots and weaken retention of saturated mixed-action slots.
- **PA12** [U] `parent/papers/current/lattice_theory/COHERENCE_FIRST_FOUNDATION.md:73-88,341`; `FOUNDATION_INTAKE_LEDGER_2026-08-17.md:136-158` (F-5, F-6) (design_only). The spine bounds couplings only through the CLR leak (fixed point set by drive duty, not presentation count) and posits one global amplitude budget, A_bound (Σa²≤E_max). A per-unit coupling resource is neither axiom nor derived law there. Argue it as a constrained-ascent active constraint or a new premise (F-5 is a never-run conjecture; LMHYP-0019 takes a per-node capacity axiom as its premise, see LD16).
- **PA16** [U] `parent/journal/2025-12-14-pulsed-wandering-drive-diversity.md:49-66`; `2025-12-13-wordmind-novelty-qa-demo.md:202-206` (measured_unadjudicated). The earliest recorded frequency dominance of a free-running read: high-frequency stopwords became the strongest basins and collapsed the decoded stream. It was cured by removing frequent items from the writes and pulsing the drive, not by bounding strength. No evidence for or against a norm bound (Kuramoto K-field language lattice).

### Limits

- **LN2** [N] `R0/MouthCapture.lean:248-251`, `:41-43`, `:137`, `:148`; `R0/RaceLead.lean:356`; `R0/DrivenLighting.lean:109` (lean_proven). Limits of the certificate at κ=2.0:
  - (a) About 2% slack: 4+2·12=28 against r_th·8(7.35−0.553)=28.59 (28.55 with Lean's r_th>0.525). C1's own cap (column 2.12) is outside (29.3).
  - (b) P≥7.35 is the 5th percentile of each recall's minimum winner power on C1's final-state trace (the minimum is 1.59), so about 5% of C1's own recalls are outside the certified regime. M≤12 comes from the same trace (max 11.92). Hk≤4 was measured on the as-built L16 106 P208 pickle (`key_currents.py`), not on C1's organism, and is not fixed (smoke 1 at D4: up to 5.48).
  - Winner power below about 7.21 is uncertified (P=6.7 gives 25.85<28; wrong-answer winners had 5.58 at P160).
  - (c) Scope: one unit's steady state, I>1/4 (a lit winner must exist), no noise, no transient race, mouth fully on the slot's own action. The SCOPE drops DrivenLighting's "no coupling to its register partner" clause, and the arm caps only mouth columns (GapBonds: within-register J is capped per entry but not as a whole).
  - (d) held_out_response and slotPush_norm_le bound each held-out slot's sub-threshold response and push (about 4·r_th=2.1 per slot at κ=2), but nothing sums over the fillers or solves the below-threshold loop. κ→(P,M,Hk)→κ′ is unsettled.
  - **Correction:** this narrows the searcher's wording that all inputs came from C1's final-state trace (only P and M did) and adds the unlisted partner-clause limit. The remedy is the arm's own `read_cert.py` (P_rec, M_rec, H_k per run).
- **LN4** [N] `R0/DepthLaw.lean:127-131,839,1221`; `R0/RaceOrderCertificate.lean:109,135` (hypothesis_open).
  - answer_ge_of_writes is named as open in two docstrings and has no declaration. as_built_certificate at q=0.9 gives 0.77 = 0.9·(1−0.1−0.042−0.001), so q=1 certifies at most 0.857 at n_W=8 (about 0.85/0.84 at n_W 9/12), far below C1's 0.997.
  - The lift-plateau bound is vacuous at the ladder's constants (bound 0 against accuracies 0.71-0.83). The live bound is q·(P(lead) − n_W·Φ(−ρ)) with P(lead) measured 0.54-0.99 (about 0.60 on L24 106 and L32 106).
  - **Correction:** G7 is mislabelled in the sweep. DESIGN_LAW §1.6 and both docstrings define it as q (a right-class winner answers right) as a measured function of rewarded answer writes (H4), not "held-out fillers + intact stored answer ⇒ right". That second link is new and named nowhere, and 11.214 shows H4's form failing (q falls late while writes keep growing).
  - The ε(D)-change claim is an inference: C1's 0.299→0.998 is about where answer writes land, not row-learning efficiency; ε's parts are "not separable on existing traces" (DESIGN_LAW H2). The direction is plausible via label yield but unmeasured.
- **LN12 + EX13** [U] `R0/HomeDilution.lean:78,147`; `R0/GapClearance.lean:135`; `D:11645-11650`, `D:11692-11694` (lean_proven).
  - (a) A context row capped at length 1 over m contexts has squared length ≤ the largest share. At K=32, p≤1/8<d0²=4/25, so the failure_home gate fails (measured winners' row lengths 0.77/0.62/0.46 at K=8/16/32). The fix was reading the row's match with a delta rule and no length cap.
  - (b) A per-unit budget does not bound the aggregate over n units (fixed_gap_grows_of_size fails once a·b·m<n·r², n>638).
  - A κ shared by a unit's mixtures (target homes overlap 0.84-0.93) gives each at most κ/√m. No answer decision reads column length, so there is no distance-style dilution; the exposure is the fixed bars (leak 0.2-0.3, mouth_avoid 3.0, noise). Analogies only.
- **LN13** [U] `R0/AdlerRelaxation.lean:60`; `R0/ExplorationHeat.lean:40` (lean_proven). At median answer drive g=0.55 a phase 170° off needs 680 steps to settle within 30°; the recall window is 800 (about 18% margin). A rule that lowers a winner's answer drive by about 15% or more can leave the worst-case recall unsettled. Monitor target-home columns (block up to 1.82 at P208 D16) on the D32 runs. The cap also shrinks the filler leak, which widens the fixed_window_iff window.
- **LN19** [U] `Foundation/Rung2_Matter_3D/CoherenceSelection.lean:173` (lean_proven). The only Lean statement about a fixed total coupling budget (3D bond stars). The program "still owes" a substrate-native resource theorem, so κ is an externally fixed constant, certified only as a sufficient condition.
- **LD1 + EX2** [N] `D:16085-16096` (11.172), `D:16148-16160`, `D:16222-16232`, `D:16258-16266` (11.173), `D:16271-16287` (11.174), `D:16326-16338`, `D:16336` (11.175); `D:15153-15160`, `D:15244-15262`, `D:15263-15283`; `org/studies/d1213_law/judge_c6k.py:20` (negative_result).
  - Under evidence_address "lit" a target's outcome reaches about one filler home per presentation. Charging the answering register instead failed at DEPTH 16 full training:

    | Arm | Seeds 105-108 |
    |---|---|
    | lit_routed | 0.383/0.302/0.794/0.555 |
    | race | 0.245/0.513/0.797/0.773 |
    | lit_routed + sibling_bar −0.15 | 0.359/0.625 |
    | XPSR (reference) | 0.729/0.852/0.841/0.818 |

  - DESIGN: "The lit address's leak was load-bearing: the filing's sibling machinery (11.118-11.119) was calibrated with failures reaching the fillers' homes". Credit "has to be redesigned as one piece" (the last quote is 11.174's entry).
  - FCXP0K inherits "lit". C1 shows the capped regime reaches the winner alone (target writes with a filler lit 0.886→0.000; winner lit 0.299→0.998), the regime race and lit_routed forced.
  - **Correction:**
    - (1) The counters (all 64 registers in use, sibling_failures 1,614-11,654, no_accept 757-5,307 against XPSR 393) are lit_routed's. Race has counters only for seed 105.
    - (2) Race moved only the outcome address and left write_target "lit"; under the bound the lit set itself loses the leak.
    - (3) Every collapse was measured on XPSR at D16, before family_credit. FCXP0K = FCX + read_pool_prior 0 + adapt_clock 1/3 + in_use trace. A sibling-search flood has not been measured on this base.
    - (4) The mouth back-drive was a conjecture on 2026-11-01 ("likely mechanism (to be checked)") and was first measured on 2026-11-08 (11.214 C0). The "59% unlit" figure is one run (seed 105's dip path), and D2 (0.310) and J3 (0.534 vs 0.763) are quarter-training older-configuration runs, D2 titled "a confounded diagnostic".
    - The bearing is an inference, not a measured effect of the bound. C1 started at P160 and cannot speak to early training.
- **LD6** [U] `org/filing.py:90-93` (comment read at HEAD: "Measured on a d282 body: well-learned answers 1.6-2.2 (median 1.46 over registers in use), worn-down ones 0.34-0.80, never-rewarded ones 0"); `D:6004` (11.48), `D:8323-8350` (11.73) (measured_unadjudicated).
  - The one earlier use of answer size as a criterion (11.73, gate_protects "established", threshold 1.0) broke learning (R2 16/16→7/16, R4 10/16→1/16).
  - DESIGN_ARM's "target homes ≈0.76" is the vocabulary-world FCXP0K organism. In Gate-type organisms well-learned answers sit at 0.8-1.1×κ, so the Gate guard should see answer_bounds>0 on target registers. The option-off twin identity does not cover this.
  - The hop in life (C4 ≥0.98) is the readout most tied to the mouth-register loop and is absent from DESIGN_ARM's Stage A.
  - Conflict: EX15 [U] says the 11.46/11.48 figures are width-16 block norms and not comparable. Unresolved; no distribution was measured.
- **LD8** [U] `docs/LEAN_TO_ORGANISM_EDGES_2026-10-15.md:42-61,96-125,242,356-359`; `docs/LEAN_ATLAS_2026-11-07.md:1131-1137`; `org/LEDGER.md:108` (measured_adjudicated).
  - The independent audit of 29 Lean-to-nursery edges found 4 VERIFIED_IMPROVEMENT, 9 SUPPORTED, 9 NO_MEASURED_EFFECT, 4 NEGATIVE and 3 UNTESTED.
  - E21 (ReciprocalBackAction capture law, optimal organ cap g*) was NEGATIVE (Spearman +0.17 against the pre-stated ≤−0.8). E06 (a zero-parameter derived threshold) was positive.
  - MouthCapture's constants are C1's own measurements, so κ=2 retrodicts C1 and the edge is unverified until FCXP0KH's screens. Derived-from-measurement caps have a mixed record (E06 positive; E21, E08, E10, E13 negative), none on an answer cap.
  - L=4 was derived under the earlier inhibition law and kept, and κ scales linearly with it (I=2L(P−LIT)).
- **LD9** [U] `R0/EPWriteGrowth.lean:145,158` and header; `D:2380` (9.20 TG11); `org/studies/d1213_law/DESIGN_LAW.md:254` (lean_proven). Only the first EP write is proven (0.31 of equilibrium at T=0.05). Later writes are a reduced simulation ("the writes slow but do NOT saturate"). TG11 (EP write recursion) and G7 are open. Nothing in the canon predicts how a rewarded answer's norm grows or how a bound changes q(n); read the effect on q from per-window slip and persistence.
- **LD10 + EX14** [U] `D:13606-13715` (11.142; d373 outcome `D:13686`), `D:14197-14230` (11.146), `D:14302-14356` (11.147; G3 fails `D:14341`); `org/studies/d373_depression/judge.out` (negative_result).
  - d373 strike depression failed K=32 on 0 of 4 seeds (0.58-0.78 and 0.63-0.76 against d367's 0.88-0.99), with 24-27 slots in use against 42-60 and no DEPTH 8 gain: "depression costs the learning, not the filing".
  - An oracle write gate took DEPTH 8 from 0.266 to 0.557, but its learned successor form failed Gate R5 on seed 106 (new rule 0.50 vs 1.00, old rule back 0.46 vs 0.00) because R5 repeats the revised cue ten times and the gate reads repetition as predictable.
  - The arm acts only above κ on a norm, not on repetition, but the K=32 guard and R5 are exactly where these precedents failed. Check the revised cue's column against κ during R5.
- **LD14 + EX16** [U] `D:19408-19490` (11.207), `D:20778-20790`, `D:21037-21039`, `D:21146-21152`; `org/studies/d1213_law/DESIGN_LAW.md:248-257` (measured_unadjudicated).
  - Accuracy rises with the right home's rewarded writes (Spearman +0.41/+0.51/+0.57). Homes with ≥80 writes answer 0.87-0.98. "The plain race chooses well, but its answers starve as families grow" (4.41 homes per class and 15 writes per home against 1.12 homes and 66 writes in FCXPB2).
  - As-built q falls late (slip 0.024→0.089 at L16 106), violating H4. The most frequent filler recurs 2-4 times per trial at D16-D32 and 7-8 at D64.
  - Wrong answers came with weak winners (start power 5.58 against 7.45).
  - At depth target homes are starved, not saturated, so the bound is inactive on them and the open question is the filler side. The certificate's winner-power lower tail sits exactly where wrong answers arose. Record column maxima of 50-91-write homes at 64 back.
- **LD15 + PA15** [U] `docs/CONTENT_K_ENERGY_THEORY_2026-07-17.md:143-181`; `program/living_mind/evidence.json` LMEV-0045; `D:7740-7743`; `parent/experiments/router_test/content_k_energy.py:1-20` and `content_k_energy_results.json`; `parent/LIVING_MIND_THREAD.md:141-142` (measured_unadjudicated).
  - Pair-local symmetric K is a gradient flow (asymmetry 2.5e-7). Row-softmax is not (0.11). The unnormalized symmetric form routes at chance (0.285), while symmetric-normalized routes (0.999) at antisymmetry 0.019: "the routing power ... comes FROM the competitive normalization, which is exactly the energy-illegal part".
  - DESIGN 11.62 cites the note for "a per-hidden-unit key budget is energy-legal", but the note proves legality only for pair-local symmetric forms and says nothing about a post-write projection.
  - For answer_bound, C stays exactly Hermitian after the column and mirror row are scaled together, so each settle remains a gradient flow. EP-contrast exactness across the projection is not covered. State it so, and do not cite the note as proving it. Argue the physics reading through the constrained-ascent or local-law route.
- **EX8** [N] `org/scale/REPORT.md:115-126,150`; `org/scale/THRESHOLDS.md:104-139,286-287`; commit c347ab5d6; `D:21250-21252` (measured_unadjudicated).
  - The quiet registers' summed feedback onto the senses grows with R (0.08 at R=64, 5.2 at 4,096, 191 at 125k). Synthetic answers 8× stronger than the trained 0.07 per coupling "made memories light through the mouth". A per-register power rectifier prototype changed no winner or action in 120 presentations at R=64.
  - The sub-threshold loop is a population sum. A per-unit bound caps each filler's weight but not their sum (for answers along one action code the top singular value is the root of the summed squared column norms).
  - **Correction:** all REPORT/THRESHOLDS evidence is about the quiet registers' push on the senses in synthetic organisms. The population-sum limit for the mouth loop is the sweeper's derivation (algebra checked by the verifier) plus 11.214's recall trace. "Supercritical in 11.61" is the sensory echo, fixed by a broadcast gate.
  - "Holds the senses at the R=64 level" at 125,000 is 1.645 for the gate alone and 1.842 only with anchored floors. "A ready physical form" overstates a prototype hook.
  - "Negligible at trained strength" is the short-trained d369 organism (a column of about 0.56). The 11.214 over-trained filler columns (3.6-8.3, i.e. 0.45-1.04 per coupling) are already in or above the 8× regime, which corroborates the capture mechanism.
- **EX18** [U] `NG/v05/artifacts/dev_diagnostics/README.md:12-21`; `NG/v05/learners.py:6,82,88-107`; `D:530`, `D:7722-7730` (negative_result). Earlier per-unit scalings, all on keys:
  - Oja recruitment (diag3) ran away; recruitment on all hidden units (diag8) destroyed winner-take-all.
  - Synaptic scaling restricted to the engaged module (diag9) scored 0.88-0.94.
  - S(1)/S(n) key scaling was "mixed, not adopted".
  - Plastic mouth-mouth bonds formed "a dominant output attractor", cured structurally by making them non-plastic.
  - Per-unit rescaling worked when restricted to the unit written; `_bound_answers` touches only the written register's units (verified at `org/organism.py:3962-3976`).
- **EX19** [U] `NG/v03/REPORT_2026-09-26.md:50-57,76`; `NG/v04/artifacts/dev_pilot/pilot.json`; `NG/lean_correspondence/G4_body_ep/rows_Spine.json`; off-main codex/nursery-ep-metaplastic-lineage-v2 @ ed7e0945a (negative_result). Uniform decay and stiffening were tried only in toy nurseries and did not help.
  - v0.3's decay 0.01 eroded the seeded coupling (1.0→0.51).
  - v0.4's gated-clr arm scored 0.296-0.370 against 0.379 where nothing learned.
  - The off-main V2 consolidation is terminal-negative: alpha ≥8 freezes out the new association (0.42→0.03).
  - The canon's own −2λK decay (CLR.lean) was never implemented in the organism (A_K NOT_IMPLEMENTED).
- **LN15 + EX20 + PA13** [U] `R0/ProjectedAscent.lean:106,252,401,423`; `program/claims/LM-HOMEOSTAT-MULTIPHASE.json`; commit 08443f8e7 (2026-07-07); off-main codex/living-mind-grounded-operator (b358778807) `ProjectedReciprocalUpdate.lean`, `EngineProjectedUpdateRejection.lean`; `parent/foundation-alpha-readout/Foundation/Rung0_Substrate/ProjectedAscent.lean` (lean_proven).
  - A monotone, wall-bounded ascent with strictly positive drive below the wall converges to the wall (1-D; multi-D only for decoupled coordinates). Columns pinning at κ is therefore the rule's definition, not a result.
  - The July attractor episode refuted a homeostat "emergence" claim because the setpoint was hard-coded ("same value, wrong object").
  - Off-main (never integrated): a projected reciprocal write is proven bounded and pair-reciprocal under componentwise premises. Counterexamples show clamped totals can hide unequal raw components and a skipped half-edge breaks reciprocity.
  - Predicts every never-cut rewarded slot ends pinned at κ. Log the fraction at κ and the spread. The projection must be pair-atomic from one raw value, as `_bound_answers` is.
- **PA1** [U] `parent/papers/current/lattice_theory/multiscale_clr_convergence.md:86-106,150-263,307-384`; `parent/research_registry/experiment_registry.yaml` EXP-LT-52 (measured_unadjudicated). The program's only theorem-level per-node multiplicative budget: if Σ_j K_ij>B then K_ij←K_ij·B/Σ_j K_ij over non-mature edges, the arm's rule form. It dilutes every increment on a binding node by about 1/d_i (ε_budget=Ω(N/B)). The remedy was to exclude matured edges from the budget. Differences: fixed W=64 competition set, L2 column norm of Hermitian blocks rather than L1 sums. Paper-derived, no Lean node; EXP-LT-52's 8/8 PASS is not independent of its inputs.
- **PA6** [U] `parent/lattice_engine/docs/canon/LM-22_flavor_b_per_entry_sgd.md:381-385`; `parent/papers/current/lattice_theory/a9_double_prime_topological_noise_unification.md:301-331` (measured_unadjudicated). A theory-derived cap (K_total in [0,1.5]) passed its 5K-step verification and then diverged in the 25K run at step about 2875 ("the 5K verification was inside the cap's delay window, not past it"). Only the upstream physics fix resolved it. A cap that cures a short screen can merely postpone failure.
- **PA7** [U] `parent/HANDOFF_V13B_DIVERGENCE_2026_05_18.md:62-94,157-166`; `parent/papers/current/lattice_theory/r0_attention_unification.md:66-71,466`; `parent/LIVING_MIND_THREAD.md:187` (measured_unadjudicated). Unbounded Hebbian growth left the read near one-hot. A total clamp bounded only K_fast and K_slow drifted; an explicit K_slow clamp pinned it bit-exactly at 1.270 ("held back by force"). The paper's cure is read-side (bounded Jacobian; clamp "architecturally unnecessary"), validated only at small scale. Lessons:
  - A bound on one channel lets growth migrate to another.
  - A cap that sits at its bound for good means the drive persists.
  - The recorded alternative cure is read-side.
- **PA8** [U] `parent/journal/theory/2026-02-12-exp20-hybrid-co-aao.md:81-84,104,120,136`; `2026-02-12-exp21-vectorized-se3-dynamics.md:137-164`; `2026-02-12-exp18-contact-discovery.md:95-100` (measured_unadjudicated, single seed). In the same K-budget substrate, saturation by early or matured edges starved later arrivals and locked in early winners (hybrid AUROC 0.472 against 0.505 and 0.530). The remedies were separate pools and freezing matured edges (EXP-PF-22: 0.594 against 0.465, but the small protein got worse, 0.763→0.694). The only measured case where a per-node budget impaired later writes. In the arm the competing edges are one unit's own 64 mouth entries, so saturation should act as rotation toward the newest write; a prediction, not a result.
- **PA11** [U] `parent/coherence-lattice-compression/docs/analysis/FASTSLOW_SCALING_2026-07-21.md:103-153`; `TWO_VARIABLE_SUBSTRATE_2026-07-21.md`; `parent/LIVING_MIND_THREAD.md:115` (measured_unadjudicated). For a bounded overlay the working β band was not monotone across scale (intersection empty at 4×), and a two-point power-law fit was falsified at the next size. The methodological lesson: a bound's working window need not transport across scale, so treat D64 as a test of the extrapolation. Twisted-XY toy; the Thread later scoped the numbers.

### Instruments

- **LN17** [U] `R0/SnapshotEvaluation.lean:86,101,112` (lean_proven). With pairwise independent units accuracy sd ≤0.177 at N=8 (≤0.14 when every unit is right with probability 4/5); expectation ≥ q̄·a_R. The ladder's evaluations jump by whole units (L32 105: 0.828 at P160, 0.602 at P256). The arm's screen margins are below this single-snapshot sd.
- **LN18** [U] `R0/SpineRead.lean:215,219,241`; `R0/PhysicalCommit.lean:65` (lean_proven). Scaling the block between a unit set U and a set S by a real factor keeps a Hermitian coupling Hermitian (scaleBlock_herm) and scales along-code power by c². The arm's rescale is scaleBlock with U={k}, S=the mouth units, c=κ/‖column‖≤1, so the smoke's "C stays Hermitian" check has a theorem behind it. PhysicalCommit does not apply (no commit bit).
- **EX17** [U] `D:21015-21029`, `D:20445-20481`, `D:20852-20860`; `D:17592-17597`; `/Users/parzival/workspace/foundation-runs/d1213/runs/L{16,24,32}_{105,106}_t{0,1}.json` (measured_unadjudicated).
  - Same-seed noise-tag pairs have sd about 0.11. FCX 105 on three noise paths scored 0.742/0.768/0.625.
  - With three paths per cell the difference of means has sd about 0.09 per cell (about 0.064 per depth), so only effects of about 0.15 per cell are readable from the frozen evaluation.
  - Sharper instruments: owners' late slip and training share (se 0.01-0.02), tag-matched checkpoint pairs, and the early checkpoints (fillers already exceed κ at P32).
  - The as-built baseline on disk is 12 runs (L16/L24/L32 × 105/106 × tags 0-1, 0.602-0.917); tag 2 was unfinished.
- **PA10** [U] `parent/coherence-lattice-compression/docs/analysis/LEARN_FROM_RANDOM_2026-07-20.md:64-76,120-137`; `SELECTIVE_PLASTICITY_2026-07-20.md:90-100`; `parent/LIVING_MIND_THREAD.md:149,189` (measured_unadjudicated). Loosening a trust-region cap 50× left the final oracle bit-identical because the raw step never reached it ("an innocent bystander"); the same dormant-clamp pattern recurs. A cap that never binds is indistinguishable from none, so report the binding frequency per rung and depth. NULL-BROADCAST concerns global scalar learning signals and neither permits nor forbids a fixed constant κ or a per-unit factor computed from the unit's own column.

## 4. Mechanisms available

Dispositions are recommended; the experiment's author decides.

| # | Mechanism (items) | Disposition | Reason |
|---|---|---|---|
| 1 | Read certificate MouthCapture (LN1 [C]) and `org/studies/d1215_homeostasis/read_cert.py` | USE | Derives κ and defines H-READ. Use it as a per-run measurement of P_rec, M_rec, H_k, coverage and the 5% tail, not as a one-time derivation (LN2 [N]). |
| 2 | Bound bookkeeping `R0/AnswerHomeostasis.lean` (0f329b0bb, post-sweep; header and declaration list read): bound_col_le, bounded_forever, held_out_every_step, frobSq_le_of_cols | USE | The bound survives every write and cut (t≤2) under any schedule, so H-BOUND is a code-invariant check. It inherits MouthCapture's scope and inputs. It models write+bound, directional and whole cuts, and identity. failure_write "reafferent" (`org/organism.py:2494-2508`) is not a listed case; it is a contraction (I−cut·M, M PSD of trace 1; checked by reading the code, [U] in EX15). FCXP0K uses "directional" (`d326_context_scale/context_world_k.py`, LD3 [N]). |
| 3 | scaleBlock (LN18 [U]) | USE (optional citation) | Kernel basis for the column + mirror-row rescale. |
| 4 | AnswerChain, RaceOrderCertificate (LN3 [N]) | USE | The only Lean link from slip e and persistence w to the depth certificate. Feed per-window bounds at every answer, not a zero count. |
| 5 | SnapshotEvaluation (LN17 [U]) | USE | Sets the evaluation noise margin. |
| 6 | Projected-ascent picture (LN15 [U]) | USE as a prediction | Over-trained columns end pinned at κ. Log the fraction at κ; not evidence. |
| 7 | Per-node multiplicative budget analogues (PA1, PA2, PA8, PA3, PA14, all [U]) | USE their cost signatures as checks; DECLINE their remedies | They are the arm's rule form. Signatures: 1/d_i dilution; "too tight B=2.0" starving early writes (EXPERIMENT_12, B=5.0 best, B=3.0 marginal); saturation locking in winners. Remedies (freeze or exclude saturated edges, separate pools) belong to another substrate (L1 sums over growing sets). |
| 8 | Soft/relaxing answer write (LN6 [C], LD4 [N], EX6 [N]; `org/LEDGER.md:123`) | DECLINE for FCXP0KH; keep as the named alternative arm | The arm is preregistered as the hard cap. Hard caps pin every over-trained column at exactly κ (fillers equal; a rewarded write cannot change the norm), and d315's recurring cues pinned slow bells at a hard cap of 16. The soft form (write scaled by κ minus the norm) keeps a compressive frequency code, is LEDGER-listed physics, and is not tried for answers (v15 organism.py has no coupling decay or shunting on answer writes; the sweeper did not search every study script). Trigger: pinning shows in the logs, or the hard cap is ruled computed. **Corrections:** the bank evidence concerns state variables, not couplings; under the soft ceiling recurring fillers' slowest bells still sit at 15.0-15.1 of 16; for the phase organ the relaxing strike was FCXP0's existing form, not chosen over a cap, and 11.197 found no loss from any cap with one row per item. SoftCeilingBank's lemmas are over a normed space, so orbit_norm_le already covers a relaxing write on a column vector. |
| 9 | In-dynamics form: a local law in the dynamics' own step (keys' trace, `org/dynamics.py` step 6; ReafferentCut template) (LD5/EX5 [N], LN7 [N]) | USE-LATER (reserve) | Needed if the harness-side rescale is ruled computed. Template: show the body measures it as a local product with no stored copy. Not built; no Lean rooting lemma. |
| 10 | Keys' per-unit normalization as the arm's own form (LD5/EX5 [N]) | DECLINE as the form; keep as the precedent | It is divisive, always-on, fixes length (a register wins by alignment, never loudness) and acts on keys only; the bound saturates above κ. |
| 11 | Context-row clip in `_gain_write` (`org/organism.py:3319-3320`; EX3 [N]) | DECLINE as a ruling; cite as a form precedent | Per-slot real row, no Hermitian mirror. FCXP0K's delta rows have no length cap (`:3296`). d330 and d336 ran the "rewarded" rule, where the clip cannot bind and nothing records it acting. The 2026-10-27 readings cover broadcasts, closure scope and the gain, not a post-write clip. |
| 12 | Context as multiplicative gain on the cue (LN11 [U]; `org/LEDGER.md:126`) | DECLINE for the mouth | The mouth's back-drive cannot be gated multiplicatively on the cue (reciprocity). It is the precedent for the same bounded-drive-against-threshold logic and a flow-realizable multiplicative form. |
| 13 | Finite-rate leak / CLR leak (`R0/CLR.lean:43`; LN9 [N], EX19 [U], PA3 [U]) | DECLINE for this arm | Not implemented in the organism (A_K NOT_IMPLEMENTED). A linear leak shrinks target homes too (v0.3: seeded coupling 1.0→0.51). Per PA3's M3, decay leaves stationary strength proportional to presentation rate, so fillers would still outweigh targets. Lean has only the linear −2K/r leak, no norm-gated lemma ("finite-rate norm-gated leak" is the sweeper's inference). Candidate follow-up. |
| 14 | Weight decay / ridge (LD11 [U], LD17 [U]) | DECLINE | Candidate EP-legal first-order descent direction, but it acts on every answer. The organism's EP write has no decay term. |
| 15 | EP self-limit (PA4 [U], F-19) | DECLINE | The toy's contrastive-with-decay self-limit does not carry over: the organism's EP write is finite-time and non-saturating (LD9). The cap supplies the missing self-limit by constraint (say so). The toy also shows the price: slower early learning. |
| 16 | Write gating by expectation (EX10 [U]) and strike depression (LN16 [U], LD10/EX14) | DECLINE | Both on the bell-reading or write side. d373 failed K=32. Weak right answers need writes (AnswerBalance trap), and a gate reaching 0 at confidence 1 changes early learning. They act at the write; the arm acts after it. |
| 17 | One-sided broadcast gate on mouth→register half during early recall (EX9 [U], LD7 [U]) | DECLINE | Not built: `mouth_hidden_scale` scales both halves and only in encoding mode, and must stay off in the EP windows. A competing physics-side closure, needing its own screens. |
| 18 | Amplitude-gated output (LD12 [U], design_only) | DECLINE | Never built. It would also zero the sub-threshold channel, so it is a candidate if residual sub-threshold slips remain. |
| 19 | Lit-gated power rectifier (EX8 [N]) | DECLINE | Prototype for the sensory half only. It would not stop lighting through the mouth's Hermitian drive. |
| 20 | Sleep-phase downscaling (EX9 [U]) | DECLINE | A timing alternative. The certificate needs the bound at every step (bounded_forever). |
| 21 | Existing failure-side levers: directional cut, clear_when_open, avoidance, heat (EX11 [U], LD18/EX12 [U]) | No change | They never raise a column. A grep of assignments into C at HEAD finds `_write` the only raising site: weaken_answer (`org/organism.py:2477-2483`) and `_reafferent_cut` (`:2501-2506`) contract; `org/filing.py:316,390-391` reset to birth couplings; keys and dynamics write sensory columns only. |

## 5. Duplicates and near-duplicates

- **EX1 [C], near-duplicate: DESIGN 11.214 C1 and C2** (`D:21000-21013` C1 prereg, `D:21160-21196` reading, `D:21198-21219` C2 prereg; `org/studies/d1213_law/run_probe.py` "anscap").
  - C1 scaled every slot's answer block to Frobenius ≤3 (unit columns about 2.12) at the P160 pickle (12 filler slots, largest 8.47→3.0), then after each answer write on the slots reached.
  - Results, one path of seed 106:

    | Measure | C0 as built | C1 |
    |---|---|---|
    | Final evaluation | 0.8099 | 0.9974 |
    | Owners' late slip | 0.116 | 0.000 (n 746) |
    | Target writes with a filler lit | 0.886 | 0.000 |
    | Target writes with the winner lit | 0.299 | 0.998 |
    | Filler norms at P256, median (max) | 7.31 (9.69) | 3.00 |
    | Target homes, median (max) | 1.07 (1.94) | 1.08 (2.14) |

  - The cap acted 23,819 times. Filing counters C0→C1: no_accept 894→195, avoiding_recalls 101→1, outcome_lit_multi 1825→159, sibling_failures 15→11, recruits_existing 0→10. These are ready-made instruments for the smoke and ladder.
  - C1's own "not shown" list (`D:21188-21196`) is what the arm still owes: one path of one seed; the cap imposed after the homes formed under strong fillers; no Gate, K=32, other depths, seeds or noise paths; no from-scratch training.
  - How the arm differs:
    - Column bound 2.0 (block about 2.83) against C1's block 3 (columns 2.12, about 6% above).
    - A rule inside `_write` (`org/organism.py:3959-3976`) rather than a monkey-patched harness hook.
    - Run from scratch, with twin, Gate, K=32 and ladder screens.
  - C2 holds only its prefix check (IDENTICAL, 0.2188) and "capped 0 slots at the pickle". No result is recorded in D to line 21380.
- **LD16 [N], names only, not duplicates:**
  - LM-HOMEOSTAT-MULTIPHASE (`program/claims/LM-HOMEOSTAT-MULTIPHASE.json`, frontier) and organ HOMEOSTAT-1..3 (`program/architecture/living_mind.json` organs[12]; open, synthesis_only; disabled in the Growth Gate v1 profile, PA17 [U] `parent/foundation-alpha-readout/experiments/lm_core/audit/living-mind-rungs.tsv:37-39`). This is a phase/operating-point controller. Do not enter "answer homeostasis" as covering HOMEOSTAT-1..3.
  - The edge-law homeostat (`docs/L2_ATTRACTOR_THEOREM_2026-07-07.md:10-12,53-61`): "the homeostat's SETPOINT, not an emergent fixed point".
  - The inert intake note `LM/intake/NURSERY_GENERALIZED_LEARNING_SHARED_CAUSAL_MODES_2026-08-26.md:51-52` and the SH05 toy guardedTrain (`R0/RepeatedAssociationAdmission.lean`; unreviewed).
  - **Correction:** `program/architecture/living_mind.json` declares per-parameter packet-frozen bounds (±declared_max) for every trainable parameter, including MOUTH mouth_periodic_readout and BODY body_reciprocal_couplings (unexercised, per-entry). LMHYP-0019 (open) takes a per-node coupling-capacity axiom as its premise. W1 and M1 toy Reviews cover per-output soft-threshold pruning, entry clip and leak, for correctness only. None tests an answer-column bound.
- **Near-duplicates by mechanism (not by claim):**
  - `organism.weaken_answer` (multiplicative scaling of C[mouth,units] and its mirror; failure-driven, not a saturating bound).
  - The keys' Hebbian trace and the context-row clip (§4 rows 10-11).
  - v14 B14's |C|≤6 projection (SCAFFOLD).
  - Parent: PA3 (draft radial projection, `parent/papers/current/lattice_theory/v4_episodic_memory_theorems_2026_05_07.md:255-345`, design_only; `parent/lattice_engine/src/bridge.rs:1453-1475`), PA14 (shipped rescale-after-write clamps incl. the mouth projector's Frobenius clamp, default off; `parent/lattice_engine/src/phase_momentum.rs:225-250,377-390`, code_only), PA1, PA2, PA4 (F-19: `parent/research_registry/FOUNDATION_INTAKE_LEDGER_2026-08-17.md:310-315`, hypothesis_open).
  - The experiment's own `R0/AnswerHomeostasis.lean` is not prior art.

## 6. Do-not-do constraints

**Lean no-go results (forbids-class)**

1. **LN9 [N]** `R0/NormalizationFlowObstruction.lean:37,74,87`; `R0/CLR.lean:43`; `R0/Spine.lean:135,144`. A genuinely non-injective block is not a time slice of a genuine two-sided flow. Do not present the exact cap (radial projection of C[mouth,k] onto the κ-ball) as the substrate's own flow.
   - **Correction:** this binds only that claim. The arm is a discrete write-then-rescale map, which the file's BOUNDARY allows (NormalizedResidualRetraction is the discrete precedent).
   - "The Lean-consistent physical form is a finite-rate norm-gated leak" is the sweeper's inference; Lean has only the linear −2K/r CLR leak.
   - "No Lean covers projected or clipped EP writes" needs qualifying. CenteredEPRefinesTwoSlotProtectedUpdate has a "projection residual" (a Hilbert projection onto the protected innovation, not a norm cap). BoundedPhysicalUpdateRefinement notes a sphere retraction "cannot silently implement an additive protected-memory write". AnswerHomeostasis.lean proves bounded-forever bookkeeping with no EP-descent content. The organisms learn by EP, not CLR.
2. **LN10 [N]** `R0/ReciprocalBackAction.lean:108,159,219,230`; `R0/Cancellation.lean:122,158`. Do not try to remove the mouth's back-drive on slots by making answer couplings one-way. In a gradient/EP-legal body reciprocity is forced, and a directed coupling has zero energy and zero force.
   - **Correction:** this holds for a gradient body. Cancellation's escape is a non-gradient overlay it does not forbid, and the operative reason in the organism is body.py rule 1 (Hermitian symmetry for EP exactness).
   - MouthCapture's budget has four levers (key current, κ, mouth norm, inhibition). The organism already uses a mouth-side lever (the mouth gap) plus broadcast gates (B09/B10).
   - "MouthCapture's budget is the generic two-body capture law" is an analogy.

**Negative results and standing failure modes**

3. Do not offer columns pinned at κ as evidence, and do not label κ emergent or untuned (LN15; commit 08443f8e7 "same value, wrong object"; LN2 [N], LD8).
4. Do not offer "direction kept, strength saturates" as evidence the read survives (PA5).
5. Do not use answer strength as a count or familiarity signal after saturation (`R0/RecurrenceSilence.lean:236` ceiling_held, LN16 [U]).
6. Do not stack the arm with lit_routed or race, and do not infer from C1 that early training is unaffected (LD1/EX2 [N]).
7. Do not key protection or gating on answer size at about 1.0, and do not halve answers still being learned (LD6, LD18/EX12: R2 16/16→7/16 and R4 10/16→1/16; R2 failed on 9 of 16 seeds). The bound acts at ≥2.0 on a norm.
8. Do not apply the rescale to all hidden units. Oja-type recruitment on all hidden units ran away, and S(1)/S(n) key scaling was "mixed, not adopted"; engaged-unit-only scaling worked (EX18; `D:7727-7729`). `_bound_answers(units)` takes the written register's units only.
9. Do not turn the cap into repetition-keyed or use-dependent modulation (d373 K=32 0 of 4; learned write gate failed R5 seed 106; LD10/EX14).
10. Do not adopt an absolute-threshold limiter without a sensitivity read (W1 heterosynaptic knife-edge; LMHYP-0030 sealed negative; EXPERIMENT_12's tight B=2.0 made the control win) (LD13, PA2).
11. Do not accept a short-horizon screen as closure (PA6). H-HORIZON (`org/studies/d1215_homeostasis/judge_1215.py:10-11`) covers D32 only.
12. Do not bound one channel and assume the others cannot grow (PA7). Enumerate every writer of C[mouth,k] (§4 row 21).
13. Do not carry the as-built ladder's fitted β and P_c to FCXP0KH, and read D64 as a test of the extrapolation (LN4 [N], PA11).
14. Do not read a single frozen evaluation (sd ≤0.14) or per-cell differences below about 0.15 (LN17, EX17).
15. Do not credit early-checkpoint gains solely to the late-erosion cure (EX7 [C]).
16. Do not cite CONTENT_K_ENERGY_THEORY as proving projection legality, and do not claim EP exactness across the projection (LD15, LN9 [N]).
17. Do not cite G7/answer_ge_of_writes as the link this arm closes (LN4 [N]).
18. Do not file the arm as physics without a ruling (LD2/EX4 [N]), and do not file it under HOMEOSTAT-1..3 (LD16 [N]).
19. Do not claim bounding answers does, or does not, hurt revision, the Gate or K=32. It is unmeasured (LD18/EX12).

## 7. Consequences for this experiment's design or interpretation

**Certificate and κ**
1. State κ=2.0 as "calibrated from `organism_held_out` at inputs measured on C1's organism, with about 2% slack", and not as "derived, not tuned" without the qualifier.
   - The inputs are winner power ≥7.35 (the 5th percentile of per-recall minimum power), mouth norm ≤12, and key current ≤4 (measured on the as-built P208 pickle).
   - κ retrodicts C1 (`D:21160`, `D:21221`; `org/organism.py:935`).
   - The wording appears at `D:21304-21310` and `DESIGN_ARM.md:52-57` (LN2 [N], LD8 [U]).
2. Treat the inputs as outputs of the arm, since κ→(P,M,Hk)→κ′ is unsettled.
   - Measure P_rec, M_rec, H_k, coverage, smallest margin and the 5% tail on FCXP0KH's own runs with `read_cert.py`, per depth, training length and noise path.
   - Smoke 1 (D4) already shows filler key currents to 5.48, winner power 6.33 at 5%, per-recall coverage 0.996 (looser pairing 0.979, smallest margin −0.19) (`D:21367-21376`).
   - Read a miss on H-READ's ≥0.90 line as "inputs outside the certified range", not "the bound failed".
3. Expect residual errors in the weak-winner (P below about 7.2), new-item and noise tails and from the sub-threshold loop (each held-out slot pushes at most about 2.1 at κ=2; no Lean sums over fillers) (LN2, EX8 [N], LD12).
4. Optional: κ is an absolute constant. A downward check (for example 1.5) beside C2's early-learning line (P64-96 share ≥0.598 supports; <0.548 reads as slowing early learning; `D:21212-21217`) guards the dose-response pattern of limiters (LD13, PA2).

**Instruments and guards**
5. Log per run, rung and depth:
   - the answer_bounds counter (`org/organism.py:3976`);
   - the fraction of units at κ by slot role (`read_cert.py`);
   - max_answer_column at every checkpoint (`run_probe.py:260,307`);
   - target-home and context-slot column maxima beside κ.
   - Headroom of κ over target homes' largest column is about 1.4× (block max 1.94-2.14, column about 1.4-1.5), not 2.6× (0.76 is a median). Context slots (columns 1.3-2.3 at P208) straddle κ (LN5/LD3 [N]; `D:20978-20983`, `D:21174`).
   - At 64 back, log columns of homes with 50-91 rewarded writes (LD14).
6. Gate. If Gate-type well-learned answers are 1.6-2.2 (`org/filing.py:90-93`), the guard sees answer_bounds>0 on target registers and is a real test, not a no-op; the option-off twin does not cover it.
   - The sweep holds a conflicting note (EX15 [U]) and no distribution, so measure the Gate organisms' columns.
   - Consider adding R6/hop (C4 ≥0.98) and A12 to the Gate guard, or say why not (LD6).
   - Read R5 with the revised cue's column against κ (LD10/EX14, LD18/EX12).
7. K=32. Keep DESIGN_ARM's conditions in the frozen entry: target ≥FCXP0K−0.05, nulls ≤0.40, contexts ≥0.95, ≤16 memories per target (`DESIGN_ARM.md:68`).
   - `judge_1215.py:12` reads target ≥0.90 only, which would not see the filing damage seen in d373 (slots in use 24-27 against 42-60).
   - Report answer_bounds there. Recurring context cues (about 1,000 rewarded presentations each) may reach κ (LD18/EX12, LD10/EX14).
8. From-scratch D32 cells are the first test of the capped regime with failures. Record sibling_failures, no_accept, recruits_*, registers in use (validity line 120 of 128), avoiding_recalls and context depressions beside accuracy (LD1/EX2 [N]).
9. Use at least 3 noise paths per cell with tag-matched pairs. Lean on owners' late slip, training share and AnswerChain's per-window e and w (LN17, EX17, LN3 [N]).
10. Early checkpoints. Fillers exceed κ by P32 (block median 4.05, `D:20978`), so early learning is exposed. FCXP0KH−FCXP0K at early P mixes the bound's cost with removal of quiet-register leakage (EX7 [C]).
11. Horizon. H-HORIZON answers the "cap postpones divergence" caution (PA6) at D32 only (`judge_1215.py:10-11`). State why D16/D24 are not extended, or add them.

**Physics and closure**
12. As built the rule is a harness rescale at the end of `_write` (`org/organism.py:3959-3976`). By the LEDGER's line (where the rule lives) that is computed/SCAFFOLD, like B14's post-write projection.
    - As a primary (C1 is the knock-out), a computed ruling leaves stage 2 earned-not-closed rather than parking the arm (`D:10353-10372`; LD2/EX4 [N]).
    - Options: (a) ask Michael to rule on the three readings, as for the context gain (`D:11111-11122`); (b) move the rule into the dynamics' own step; (c) file it computed and keep the stage open.
    - List answer_bound among the C6 forms (`judge_c6h.py` does) and state what each unit holds and what is global.
13. Replace the ENTRY_CAP sentence at `D:21302-21303`, which `org/organism.py:922-935` and `DESIGN_ARM.md:3-5` already corrected.
    - Cite the keys' trace (a law inside `dynamics.py` step 6; its harness form is labelled "computed", `org/keys.py:96`) and the context-row clip (form only; delta rows have no length cap, `org/organism.py:3296`) as precedents, and B14 as the SCAFFOLD counter-precedent.
    - ENTRY_CAP binds near column 48 (24κ) and has never been active in a trained organism [U] (LN14+LD19+EX15, EX3 [N], LD5/EX5 [N]).
14. Claim only what the Lean gives:
    - C stays exactly Hermitian (scaleBlock_herm; `bound_col_le`).
    - Each settle remains a gradient flow.
    - The bound holds at every step for the modelled write and cut cases.
    - EP-contrast exactness across the projection is not covered (LN9 [N], LD15, LN18).

**Interpretation**
15. Pinned columns and "direction kept" are not evidence of a surviving read. The evidence is read-level (H-READ coverage, no filler lit, slip). Pinned columns carry no frequency information (LN15, PA5, LN16).
16. Closing the answer link does not by itself certify stage 2.
    - Under as_built_certificate q=1 certifies at most 0.857 at n_W=8 (C1: 0.997).
    - P(lead) (0.54-0.99; about 0.60 on L24 106 and L32 106), n_W, s²(D) and ε(D) stay hypotheses.
    - The arm changes ε(D). Give the 64-back prediction P(lead) as an explicit input with its interval committed first.
    - chain_ge_const needs per-window slip bounds at every answer (LN4 [N], LN3 [N], PA11).
17. The strong-side record predicts no cost to revision (a halved old answer slows revision), and the exposed side is weak answers (0.34-0.80) (LD18/EX12).
    - PA9's algebra predicts faster revision of over-trained slots and weaker retention for saturated mixed-action slots. Test both on R5, A12 and filler/context slots (LN8 [N]).
18. The per-unit certificate is silent on population sums over the slots the mouth hears (128 registers now, more at 64 back). Record Σ column² per action beside per-unit coverage (EX8 [N], LN12/EX13).
19. Name the soft/relaxing write as the considered-and-declined or reserve alternative. Report the spread of columns at κ to show whether pinning discards usable information (LN6, LD4 [N], EX6 [N]).

## 8. Completeness critique

- **Modality not run.** External literature (neuroscience synaptic scaling and BCM, ML weight-norm and max-norm work) was not searched by any modality. It matters only if the write-up claims novelty.
- **Measurements that do not exist.**
  - No answer-norm distribution (column norms by slot role) for Gate or K=32 FCXP0K organisms, and no baseline P_rec/M_rec/H_k on as-built runs at other depths. The instruments now exist (`read_cert.py`; max_answer_column in `run_probe.py:108`) but have not been run on those.
  - The filing.py (1.6-2.2 at width 64, d282) versus body.py (1.61-1.82 are width-16 block norms) conflict is unresolved (LD6 versus EX15).
- **Results pending.** C2 has no result (D ends at 21380); smoke 2 is in progress. C1 is one path of one seed.
- **Claims unverified (51 of 75).** The ones that carry decisions:
  - LD6 (Gate answer scale), EX15 (ENTRY_CAP never active).
  - LD8 (edge-audit verdicts).
  - EX9/EX10/EX11 (alternatives and leak history).
  - LD14/EX16 (64-back starvation; winner-power tail).
  - The parent K-budget lineage (PA1, PA2, PA8: single-seed protein folding).
  - PA3 (draft proofs, not kernel-checked).
- **Inferences flagged by sweepers, not measured.** The sibling-search flood risk (LD1); the ε(D) change (LN4 [N]); "the cap speeds revision" (LN8 [N], PA9); "finite-rate norm-gated leak" (LN9 [N]).
- **Sources not read.**
  - The other ~360 Lean files (atlas rows only); no proof-level search for population-sum or aggregate sub-threshold-loop lemmas (the gap in LN2(d)).
  - D outside the listed sections; `NG` v08-v14 beyond grep; the all-ref heap (the ed7e0945 summary second-hand); foundation-runs scratch (C1/C2 JSON, d1214 traces); other worktrees.
  - Parent: protein_folding scripts 13-51, lattice_engine/src (sampled), coherence-lattice-compression scripts and artifacts, PDFs.
- **Post-sweep changes not swept.** D:21275-21380 (11.215), HEAD 49002eb17's new files (`AnswerHomeostasis.lean`, `judge_1215.py`, `horizon_chain.py`, `read_cert.py`, `run_probe.py` changes). `judge_1215.py` says "PREREGISTERED" but D has no entry freezing its arm lines yet. If 11.215 freezes new claims, re-run the ledger and experiments modalities on them.
- **Searches still worth running.**
  - Measure Gate and K=32 organisms' answer columns from the d282/d283 bodies or pickles, to settle the LD6/EX15 conflict.
  - Run `read_cert.py` on as-built FCXP0K runs at D16/D24/D32 for the baseline input distribution.
  - A proof-level Lean search of the unread files for aggregate sub-threshold loop bounds.
  - Re-read the C2 outcome when it lands.
  - Obtain Michael's ruling on whether a harness-side post-write rescale counts as physics. None is on record (LD2/EX4).
