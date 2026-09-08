# SH-01: branch-local Lean candidate

Status: **author-verified Lean candidate**. The complete owner compiles without
warnings and the final all-owned transitive axiom audit passes.
There is no independent review, scientific WorkSpec execution, native
adjudication, hypothesis-state change, capability credit or main merge.

## What the candidate proves

The owner is
[`BoundedLocalAssociationLearning.lean`](../../Foundation/Rung0_Substrate/BoundedLocalAssociationLearning.lean).
Its main declaration is
`Foundation.Rung0.BoundedLocalAssociationLearning.sh01_learning_probability`.

For every initial two-cell tick vector with `abs(k[i]) <= 32768`, every
independently chosen two-bit task map, either selected cell and either training
polarity, one correctly labelled local update has probability at least
`31/32` of simultaneously decreasing the selected cell's expected fresh
six-step prediction error by at least `1/2048` for **both** cue polarities.
The other cell is exactly unchanged, so uniform four-cue bank risk drops by
at least `1/4096`. All random paths preserve the outer physical tick domain.

The probability is over the defined independent branch/trial/step product of
fair hold bits and uniform 16-bit words. The two 16384-trial branches reset
each trial to the positive live phase and use six lazy steps, the prescribed
degree-12 integer polynomial and floor cutoff. The risk is expected error
under fresh finite replay, not equilibrium error and not certain correctness
of an individual answer. No success or concentration certificate is a premise
of the main theorem.

This is a finite supervised two-cell reference, not IL-01's square-chain law.
It changes substrate couplings; it does not establish learning without any
persistent state change. Addresses, phase encoding and polarity equivariance
are supplied. Repeated updates outside the smaller initial domain, learned
routing, trajectories, delayed credit, continual learning, continuous-flow
realization, machine/engine conformance, a transformer hybrid, speed/energy
advantage and claims about nature remain outside this result.

## Coverage of the unchanged mathematical obligations

These are author coverage findings, not an independent acceptance report.
Names below are in the sole owner namespace.

| Obligation | Compiling declarations and scope |
|---|---|
| Physical energy and budget | `six_site_energy`, `local_energy`, `primitiveCoupling_reciprocal`, `primitiveCoupling_total_mass`, `physical_phase_alignment`, `physical_oscillator_amplitude`: actual ordered-pair Kuramoto energy, reciprocal nonnegative embedding, unit amplitudes and exact phase observation. |
| Integer sampler | `polynomial_identity`, `sampler_error`, `cutoff_interior`, `integer_division_bounds`, `ordered_evaluation_exact`: the specified polynomial/division circuit, not an irrational-probability oracle. |
| Conditional EP and finite nudge | `conditional_EP` specializes the existing `finiteTempEP` to negative embedded energy and the actual binary loss; `conditional_gibbs_probability`, `conditional_alignment_mean`, `conditional_centered_contrast`, `finite_nudge_alignment` identify the reference and derive the finite-h direction and margin. |
| Replay and product independence | `innovation_is_product`, `step_product_to_history`, `history_replay_law`, `training_product_to_histories`, `train_replay_conformance`, `training_product_to_outputs`: deterministic reset replay equals the law used in the proof. `trial_lawMean` and `branchMean_bias` pay finite settling and sampler bias separately. |
| Finite sample event | `sampleMean_expectation`, `sampleMean_variance`, `sampleMean_chebyshev`, `goodTraining_probability`: product-coordinate variance, concentration and the common `31/32` event. |
| Local integer write and domain | `write_step`, `train_physical_all_paths`, `train_other_cell`, `selected_update_locality`, `incident_couplings_determine_parameter`, `physical_write_support`, `physical_write_entry_bound`, `four_write_locations`: exact count-to-parameter write, selected information/support, four possible ordered-entry changes bounded by `1/16`. The `train` signature has no private task-map argument. |
| Actual finite prediction | `prediction_product_law`, `predictionRisk_is_actual_readout`, `sh01_learning_probability`: free six-step integer prediction and the simultaneous selected-cue/bank improvements. The `predict` signature has no teacher input. |
| Nonvacuity and controls | `zero_state_nonvacuity`, `four_independent_task_maps`, `no_write_risk`, `reversed_control_same_event`, `wrong_teacher_swaps_arguments`, `wrong_teacher_worsens_on_good_event`, `shuffled_teacher_zero_mean_write`, `excessive_step_positive_mass_failure`. Reversal worsens true risk on the same good event; wrong teacher improves the opposite task; balanced independent shuffled labels give zero **mean signed write**, not zero every-sample write or unchanged nonlinear risk. The oversized-step failure has positive mass under the actual history law, whose equality with the word product is proved. |
| Bounded resource ledger | `ordered_prefix_zero`, `ordered_prefix_next`, `ordered_atomic_ranges`, `sampler_arithmetic_ranges`, `magnitude240_fits_signed256`, `exact_training_trace_counts`, `remaining_resource_counts`: the ordered evaluation's intermediate range bounds and exact replay counts. These are mathematical integer-range proofs, not certification of compiled 256-bit code. |

Training has 196608 lazy steps/hold bits, 3145728 resampling bits, 3342336
total fair bits and 32768 trial resets. Prediction has six steps and 102 bits.
The reference additionally supplies two cue/reference phase assignments, two
nudge settings, one nudge removal and one local tick transaction affecting at
most four directed coupling entries. No device timing or switching-cost
certificate is inferred from this accounting.

## Exact-source verification

Final source SHA-256:
`a5b4a758e8dad4f36dea338ed910249a9f7e679693784ac87a0f3ee897c4ead1`.

- [Build call 025](attempt/call-025/result.json): PASS, exit 0, no warnings;
  [raw log](attempt/call-025/raw.log) includes literal printed types of the
  learning headline, shuffled mean-write control and positive-mass failure.
- [All-owned transitive axiom audit 026](attempt/call-026/result.json): PASS,
  exit 0, `theorems=304 forbidden=0`; [raw log](attempt/call-026/raw.log).
  This count includes generated theorem helpers, not 304 handwritten results.
  The frozen auditor
  rejects owner namespace escapes, new axioms and any transitive axiom other
  than `propext`, `Classical.choice` and `Quot.sound`; private helpers are
  included. The earlier call 005 pass covered an earlier source, not this one.
  Final build, audit snapshot and delivered owner all have the same SHA-256.
- `./foundationctl check --strict`: PASS at 31 claims, 21 packets, 1929
  events, 18 organs and 537 registered Lean nodes. This owner deliberately
  adds no registry node.
- The final owner contains no `sorry`, `admit`, new `axiom`, `unsafe` or
  `native_decide` token. Historical failed source snapshots and their error
  logs remain intact; they are not the final build.
- Whitespace checks pass for the authored owner and report. The whole staged
  artifact diff flags trailing spaces emitted by Lean in the immutable raw
  failure logs of calls 008, 016 and 018. Those logs are deliberately preserved
  byte-for-byte rather than edited to make a formatting check green.

## Attempt custody and costs

This is the single attempt begun in [begin.json](attempt/begin.json) from
commit `f28e102841067fac426f49c68278685520da432d` under
[ATTEMPT.md](ATTEMPT.md). Frozen hypothesis definition:
`LMHYP-0041 / c210d491f6f499a55156ab9d84643135e16073366cb707c779dabda02d817ecf`.
No constants, task domain, sampler or scientific target were retuned.

Every compiler/audit call used the frozen `check.py` entry, preserving an
immutable numbered source snapshot, log and receipt. Failed calls consumed
their slots. The initial missing inherited import was repaired by an ignored
read-only symlink overlay to the verified canonical cache; no dependency
tree was copied and canonical oleans were not rebuilt. A concurrent call
request was rejected by the lock before a compiler launch or slot allocation;
there was never a second concurrent Lean user.

The limits are 7200 wall seconds, 72 compiler/audit calls, 6 GiB of new
artifacts and a 20 GiB free-disk reserve. Final verification completed at
3251.9 seconds (54.2 minutes), using 26 calls: 24 builds and two audits.
Nineteen intermediate builds failed and remain recorded; neither audit
failed, and no call timed out. The final audit took 226.6 seconds within its
300-second invocation ceiling. The attempt occupied about 7.4 MiB and the
volume still had about 27 GiB free. See the non-authoritative
[authoring closeout](AUTHORING_CLOSEOUT.json).

## Remaining work and handoff

The next step is one independent exact-source mathematical/implementation
review of this candidate and its unchanged claim fences, followed by the
appropriate adoption/registration/adjudication and merge workflow. Those are
still outstanding. The earlier intake's proposed native instrument has not
been qualified or silently replaced by an accepted instrument here; this
driver records bounded **branch authoring** only.

Do not restart this authoring attempt, relabel it an accepted scientific run,
reopen completed IL-01/Phase49 work, change the open hypothesis's status by
prose, or start SH-02 on this document's authority. Main and inherited Lean
owners remain unchanged.
