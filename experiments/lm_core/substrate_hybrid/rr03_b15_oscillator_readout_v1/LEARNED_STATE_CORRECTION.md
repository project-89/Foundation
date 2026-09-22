# Sole prospective learned-state source correction

Initial static source Review HOLD at `d9f02845e0bd3464fd5a2fd1f3e293baf95367b1`
by `fresh-lm-core-software-referee` found two concrete defects: null error
summaries stayed zero despite nonzero exact scores, and failed validation could
omit paid reader work from summary accounting. Recovery also needed per-response
exception handling so malformed JSON could not suppress remaining audit slots.
Raw response artifacts were retained, and no false runtime PASS or learned-state
execution occurred. The initial source remains immutable in Git history.

Distinct `fresh-lm-core-evidence-adjudicator` inspected these paths and authorized
one bounded prospective correction in its 2026-09-22 message, requiring an exact
static recheck before integration/registration. This is instrumentation repair,
not a runtime result or a grant of scientific credit.

All modes now report actual reconstructed-versus-exact score errors. Only the
evolved mode has the unchanged <=1/64 accuracy gate; intentional nulls retain
zero-output/abstention requirements. Reader-reported valid-shaped costs and
state/trace sizes are captured before validation, explicitly unverified. Validated
costs remain separate. Unverified/partial responses and unknown missing work are
identified; failed evaluator partial work is explicitly unquantified, not zero.
Recovery preserves all 24 audit slots and requires both valid verification and
byte equality to count verified costs or pass recovery. All raw bytes remain.

Reader/kernel, dt, step count, thresholds, census, chronology, selection,
inherited controls and every resource ceiling are unchanged. No new fixture,
compiler, build, owner import, cue execution or learned-state query was used to
make this correction. Corrected pins/manifest bind these exact source bytes.
