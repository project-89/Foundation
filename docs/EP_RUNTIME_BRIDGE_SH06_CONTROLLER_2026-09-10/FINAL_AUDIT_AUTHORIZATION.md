# Explicit final audit window — same-attempt call009

2026-09-10. The user answered “yes” to: “May I authorize that final audit as one
same-attempt call, capped at five minutes, with no source or test changes?”

This explicitly permits ONE owned-axiom audit after the original elapsed
deadline, for at most 300 seconds from actual process launch. It is call009 of
the existing attempt, not a new attempt or a reset of consumed calls. The
original begin.json, original deadline and calls001–008 remain unchanged.
No further execution, retry, rebuild, test/source change or scientific/main
promotion follows. A later need for authority must be reported, not inferred.

Exact source: 6249a05570c3564bb97a29cb89ed4022a7b16361931fcd4087dddb8acaba9085.
Exact compiled controller: fe635985ffee242f34cd374df2b218cc0b9b10ecdb8254b106037aeb3ec12bdc.
Diagnostics remain the corrected and successfully checked bytes. Run the
UNCHANGED axiom_audit.lean, checking all declarations owned by this module,
including generated declarations and definitions, for only propext,
Classical.choice and Quot.sound.

audit_once.py explicitly validates the old frozen inputs and authorized
corrected-diagnostic hash, inherited source and compiled kernel, exact repaired
source/artifact and their successful build/diagnostic receipts. Its invocation
supplies the reviewed runner/authorization digests. The call009 receipt records
the original time origin/deadline AND the separately authorized audit window;
no clock value or frozen hash is spoofed. Retain the same lock, 20-GiB disk
floor, 100-MiB artifact ceiling and child 8-MiB per-file cap. No dependency copy,
download, full build or concurrent Lean process.

Independent review of this narrow authorization/instrument precedes execution;
independent exact-result review follows. Only successful audit plus the existing
source/diagnostic evidence can close this source slice. Whole SH06, transformer
integration, registry integration, main merge and scientific acceptance remain
separate and unclaimed.
