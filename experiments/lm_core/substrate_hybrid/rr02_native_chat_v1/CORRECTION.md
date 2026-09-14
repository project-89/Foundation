# Native-chat generation 1: the sole adjudicated machinery correction

Freeze this note before repair. Same Work
`lmw2-6dfbb4a22d6d1f482a2d3fbc52fe954d`, same display/question/command identity.
Generation 0 Spec `347fe4abed2f71467c66848c85d869defe68d6a0cbdb45ca6ae00a7b7e97d4e3`,
Candidate `4b8ffd8417420d7660d31857b0996bf5ecef8d91f0dce0512790c6ccc5f9b25d`,
SOFTWARE FATAL `57796a994ff58bdff670197cc0c9de139056189304264add58ea6754acfe4794`
and CORRECTED/deny Decision
`06c9e7ea0bd799514796b85925447ecf3bf58a15f5196933eb98e4232975456c`
are preserved in clean-main ancestry. That Decision and its complete bound
report, not this note, authorize the exact six-path correction and one g1 run.

The prior invocation ran 17 successful non-model fixtures and loaded the model,
then failed in the first prepare before scoring. There is no native-chat score
table or after-batch digest. Its raw operational receipt identity is
`a0bbb9b44de6abe204a2b5655c0fb76f5aafbc5012d474c21b431948caa9a1f2`,
run `20260914T000934Z-52fe954d-check-rr02-native-chat-i-e866eca7`.
Preserve `instrument_result.json` SHA256
`495f36d9f342a6d43bd6c3c6e1aa57a28dfa9f4e154eb7342f87990422c39953`.
The pinned API's return_dict default is True; the caller and mock wrongly
assumed a list. Its actual failed object was not printed. This is an API-shape
defect, not evidence of model or substrate inability.

The complete repair is fixed as follows:

1. Add `return_dict=False` only to the tokenized native chat call. Keep rendering,
   all guards and equality checks unchanged. No general conversion or fallback.
2. Give the fake API its real `return_dict=True` default; default tokenized
   output is a mapping and explicit False returns IDs. Existing renderer tests
   assert the explicit request and distinguish both shapes. Keep all 17 methods
   and other substantive assertions; no separate test or tokenizer probe.
3. Change only the result basename to `instrument_result.g1.json` and effective
   checker/outer constants to 836/866 seconds. This preserves the g0 result and
   the original aggregate time ceiling: 33.397491 + 866 = 899.397491 seconds.
4. Refresh the three changed source hashes and add this note to the source lock:
   18 pins, 14 inherited pins unchanged. Add `manifest.g1.json` as a descriptive
   reference only; do not register it as a new Work. Publish the authorized
   successor Spec with exact predecessor and Decision, new source-lock digest
   and appropriately narrowed claim wording.

Original PLAN, REVIEW_SCOPE, manifest, all g0 source snapshots and failure
objects/results remain immutable in their original custody. No old plain-prompt
source/results, model/runtime files, evaluator, scorer or process controller
change. The same native template, unchanged user content and leading-space
suffixes, unnormalized likelihood, tie rule, 256-token cap, 72 queries/144
source-accounted forwards, controls and 32/32 gate remain binding.

After corrected source and g1 Spec reach clean main, exactly one invocation may
use `--allow-new-attempt --timeout 866 --min-free-gb 20 --max-output-mb 16` for
generation 1, never generation 0. Checker 836 seconds; sampled RSS 6 GiB; all
17 fixtures precede one model load. There is one remaining SOFTWARE recheck and
distinct terminal Decision, not a renewed review budget. Either operational
failure or a completed negative table exhausts this correction; no further
source repair, standalone probe, test repetition, retry or configuration search.

Both historical failures remain first-class. Native chat is still the second
post-failure configuration on an exhaustively screened public task, not semantic
holdout, isolated causal diagnosis or acquired memory. Unequal suffix lengths,
fixed likelihood, whole-wrapper intervention, batch-only frozen checks,
source-accounted forwards and cooperative sampled resource bounds remain.
Passing qualifies only the finite supplied-fact interface. All SH06/RR01 adverse
comparisons, bypass ties, costs and conditional limits remain. No full learning
study, hypothesis/registry/rung/scientific promotion, transformer or oscillator
advantage, physical device, real-time/infinite learning or consciousness credit.
