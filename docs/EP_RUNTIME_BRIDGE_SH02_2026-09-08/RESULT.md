# SH-02: finite observed-successor acquisition

Status: author-verified branch-local candidate. Authoring is closed;
independent review and stage acceptance remain pending. Successful build
003 and corrective joint audit 005 bind the same source hash. The audit
checked 304 SH-01 and 76 SH-02 theorem declarations, including generated
helpers, with zero forbidden axioms. AUTHORING_CLOSEOUT.json binds the
receipts and the preserved original audit timeout.

The 456-line owner is
`Foundation/Rung0_Substrate/ObservedSuccessorAssociationLearning.lean`.
SHA-256: `0a2c048c3efac75dc5f796314f8d5fa5c32448afec40b0e4d2b315f36f9ae90b`.
It imports the unchanged SH-01 owner, not a supplied successful successor map.
Namespace throughout: `Foundation.Rung0.ObservedSuccessorAssociationLearning`.

## What the theorem actually says

For each of the four deterministic two-symbol successor tasks, start the
two SH-01 cells at zero. Observe one transition from each predecessor in
two deliberately reset episodes. Each previous symbol is latched before
the current symbol arrives; the latter supplies the training observation.
There is no private successor-map input to the student updater or readout.

`sh02_observed_successor_probability` proves that, with probability at least
15/16 over the literal two-episode training-word product, all four fresh
predecessor/polarity queries reduce expected zero-one prediction error by
at least 1/2048 from their own zero-state baselines. The uniformly averaged
error is therefore at most 1/2 - 1/2048. The same event covers both the
training polarity and its held-out opposite. Every path, including the
bad event, remains inside SH-01's initial parameter domain and hence its
physical domain.

`sh02_literal_fresh_readout_probability` expresses this directly using the
six-step, teacher-free `readSuccessor` and independent fresh prediction
words. The probability 15/16 is **not** 93.75% prediction accuracy. The
guaranteed error improvement is small, and no unconditional expectation
over bad training outcomes is asserted.

## Frozen obligation coverage

| ATTEMPT.md group | Main declarations / evidence |
| --- | --- |
| 1. Causal observation interface | `advance`, `previous_does_not_write`, `previous_latches_only_past`, `unmatched_current_no_write`, `observed_outcome_calls_same_learner`, `observation_consumed_once` |
| 2. Same learner, exact coverage, all-path composition | `acquireRecords`, `observedPairs`, `learned_replay`, `learned_coordinate`, `train_initial_of_fresh_cell`, `first_episode_initial`, `learned_initial_all_paths` |
| 3. Finite acquisition and actual readout error | `good_acquisition_probability`, `fresh_readout_error`, `learned_fresh_query_improves`, `learned_bank_error`, both `sh02_*_probability` headlines |
| 4. Held-out versus unseen edges | `held_out_polarity_improves`, `unobserved_address_unchanged`, `observed_data_indistinguishability`, `unseen_edge_no_acquisition`, `unseen_task_counterpair`, `concrete_reverse_ambiguity`, `four_task_capacity` |
| 5. Controls and nondegeneracy | `noLearningArm` retains the same proposal and discards its write; `no_learning_bank_error`; `shuffled_transition_zero_mean_write`; `one_sided_swap_strictly_worse`; `one_sided_swap_witness_probability`; `simultaneous_slot_port_swap_covariance` |
| 6. Physical/resource identity | `learned_physical_all_paths`, `learned_coupling_reciprocal`, `learned_coupling_mass`, `learned_six_site_energy`, `acquisition_trace_counts`, `acquisition_trial_reset_count`, `observation_schedule_length` |
| 7. Verification | Build 003 passed with no warnings; corrective joint audit 005 passed for both owners. Calls 001/002 retain earlier elaboration failures; original audit 004 retains its timeout. The additive correction and unchanged shared budget are recorded in AUDIT_REPAIR.md; exact receipts are in AUTHORING_CLOSEOUT.json. |

The probability proof multiplies the two independently derived SH-01 good
event probabilities: `(31/32)^2 >= 15/16`. It does not posit successful
learning in a premise. The crucial sequential invariant is derived only
for a zero cell written once; no general repeated-update closure is used.

The original audit implementation's timeout is not relabeled a pass. Its
duplicate import and two full environment scans motivated the additive
single-pass instrument correction in `AUDIT_REPAIR.md`. The proof source,
original frozen files, declaration-ownership coverage, axiom allowlist,
trust level and attempt budget were not changed. The new instrument is
part of the eventual independent software/formal review surface.

Verification finished 1155.1 seconds after the one authoring begin: five
compiler/audit calls out of 48, within the original 5400-second cap. The
single-pass audit took 244.4 seconds, inside the unchanged 300-second
per-call limit. Local attempt artifacts, including the new cached olean,
occupied approximately 1 MiB; inherited dependency caches were linked
read-only, not copied. No original budget or failed receipt was reset.

The nondegenerate port control uses the observed edge false -> true.
Swapping only stored temporal slots or their interpretation writes cell 1
instead of cell 0. On the derived forward good event, the original forward
query strictly favors the correctly ordered arm. Swapping both storage
and interpretation returns the original trained state exactly. This is
an observation-interface control, not an unproved physical block-adjoint
claim. The shuffled control proves zero mean signed parameter write,
not zero nonlinear predictive benefit for every realization.

## Explicit limits

Two controlled predecessor starts, fixed exact addresses, noiseless
outcomes, fixed temporal ports, fixed polarity coding and exactly one
write per cell are supplied architecture/exposure assumptions. The task
family has two independent bits; the cardinality theorem is not a global
information-capacity upper bound for the integer state space. Held-out
polarity is an exact code transformation, not arbitrary cue corruption,
new-edge discovery or fixed-slot-free generalization. Noninjective
successors have no unique reverse interpretation.

The inherited physical object is six unit oscillators with the same
reciprocal couplings and mass one. Its SH-01 heat-bath sampler is unchanged.
Two training episodes use 393216 sampler steps, 65536 trial resets and
6684672 random bits; the observation schedule has four external symbols.
A prediction uses six steps / 102 bits. Matched shuffled-label comparisons
give every arm one extra fair label bit. These are reference-algorithm
counts, not compiled-machine performance, hardware energy or timing.

No native scientific execution, accepted SH-02 Decision, hypothesis
update, NodeMeta/umbrella/formal-map promotion or merge happened here.
LMHYP-0004/0005 remain open. SH-03 must still connect prediction to actual
bounded actuation or an explicit failure outcome; nothing here proves
routing, trajectories, continual learning, transformer benefit or agency.
