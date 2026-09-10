# Independent profiling review — PASS with limitations

Root-transcribed independent read-only review, `/root/sh06_contract_referee`,
candidate dfd609fd86f33f832263178d3bee4a715cd0bc79. Not a native Review or
referee-owned commit. Prompt required “a review that finds nothing is a FAILED
review” and permitted FATAL. Supplied runner/authorization hashes verified.

Runner pins source, corrected diagnostics, compiled artifacts, original begin
and inherited inputs. Only call006, same time origin/call cap, shared lock and
resource checks. No modified test or additional Lean process.

Binding limits: profiling/sampling perturb time, so this is not a performance
benchmark; PTY visibility is not guaranteed for every stage; two stack samples
are instantaneous activity, not complete cause; cooperative polling remains and
host sampling can briefly delay checks; runner exit is not diagnostic success.
Interpret child exit, stop reason and raw output separately. The run may proceed
within the original deadline. Reviewer performed no execution or edits.
