# RR02 V2 inventory repair — independent SOFTWARE review

Verdict: PASS, exact source-bound engineering qualification only.
“A review that finds nothing is a FAILED review.” FATAL remained available;
the real original defect and residual limits below are retained.

## Target, authority and actual evidence

Work `lmw2-8d6586c618858e140c4704e8a134a5a5`, generation0.
Spec `5af446229dc3043f58ac4bf30d08f8a655e66d5dc684f1c58a0864863a8f4f48`.
Candidate `d22d89fb6d0cbc16558358d7429d6bd5c16ecdc0755b8a4d4bc8e328fb4bd151`;
commit/tree `fb4bb568a81b9e134f4c1735df2bcf7efc2878d3` /
`25e2cf15c71460b0497c9bfabcdaf85643457a87`.
Closed producer `c1796f92b663f3e20e7a22dcbf6b1a290bab8a2c`.
Registered main `3b7219dc2751b37da01655718f6a14045e246085`.
Donor `3c7eb518e2ae11b5858245a68b415009d4170c78`, base
`a89c2fae3f3d3202f30d8f9ac409661e4bf4dd2b`; PLAN-alone `e59864b6`.
Fresh user repair/fresh-attempt authority is preserved in PLAN/Spec, not inferred
from the old blocked Work or unused time.

Sole run `20260914T191054Z-a134a5a5-check-rr02-hybrid-invent-33b3b202`.
Raw archive: Git-common `foundation-coordination-v1/research-runtime-v1/runs/<Work>/<run>`.
Internal receipt SHA256 `e732c3280c019f195bd475d9d16d0491afcbd0d6351c3e5e0e2dc2491ec12c6a`.
Focused receipt SHA256 `d924c388240ce94bf7354807ebb9f9b3c8d25d8b77f7107f7a76ab7f172e0335`.
Stdout3208 bytes SHA256 `d985501f3f92c54ea1be4dbb13ba63ed8aee4a5110de360d7d6c759b806f5501`;
stderr687 bytes SHA256 `ddb08013ada226ea271be272ff7d630bc028a453ff335f8a9414df8285c3825e`.
I independently recomputed canonical object/receipt and stream hashes, exact
command/environment equality, all12 donor/current/Candidate postimages and all60
source seals. Candidate adds those12 paths plus its focused receipt only.
Binding itself is the exact17518-byte postimage SHA256
`c9ea4dc182941f68eac387fb73f716c713bf12579659f87d8a4afe8cb4bef906`.

Actual stderr:8inventory tests6.134s,5binding0.104s,28V2custody4.192s,
15V1rulers0.494s,10V1mechanism89.511s,28V1custody4.059s, all94 OK.
Independent AST method counts agree. Native exit0,123.415028s,1800s ceiling,
reported peak RSS650395648 bytes; no truncation/lifecycle/cleanup errors.

## Attacks, repair and limitations

**Original real failure repaired at its actual seam.** V1 rejected a valid
3462-byte indented inventory by comparing it to3006 compact bytes. I missed
that in my original source/launch review; the old PASS and final FATAL remain.
V2 retains the accepted raw size/hash check, rejects duplicate JSON keys, then
compares canonicalized parsed objects rather than incompatible raw encodings.
Canonical content comparison distinguishes Boolean/integer aliases. Tests reject
compact raw replacement despite equal content, corrupt/truncated/extended bytes,
wrong size/hash, changed expected content/type, duplicates and linked inventory.

The actual unmocked locator test returned the existing authenticated runtime and
Qwen directory, reporting3462 bytes SHA256
`636db2da97f88eaf8aaadab22a9a27ff02993fc13fcf9bc3822ade7bab3a669e`.
Its source leaves locator/runtime verification unmocked, guards Backend and tape
calls, and verifies inventory bytes/mtime unchanged. This is substantive coverage
of the previously missed seam, not merely an emitted passed flag. It authenticates
existing runtime files and inventory, not an actual Qwen load or inference.
The unchanged Model initializer must still verify Qwen payloads/package versions
and perform the74 mandatory plants in the future scientific invocation.

**Scope substitution resisted.** V2 execution is byte-identical to V1 but resolves
relative V2 publication/binding. Runner changes only the split execution import
and inventory helper. V1 backend/artifacts/experiment/protocol/memory/metrics/
workers/replay remain byte-identical; actual worker paths still point into V1.
I checked identical census, domains, limits, thresholds and four accepting
dependency triples in preregistrations. V1 unused evaluation domain is deliberately
retained, not represented as fresh independent sampling. V2 output/protocol/
command/claim identities are distinct. Old V1 source, including its defect and
binding, spent claim, raw failure, final FATAL and BLOCKED Decision079d72be remain.

The60 seals bind actual reused source and adverse old provenance; the blocked
Work is not an accepting prerequisite. Fixed publication REQUIRED_SOURCES names
the actual reused V1 implementations, not nonexistent V2 copies. Two shared
changes add only an explicit V2 registrar entry and lazy fixed-binding publisher
route. No common kernel/schema/fence/certificate or generic bypass changed.
Old V1 binding tests are historical rather than rerun against changed shared
routing pins; the new binding tests cover current closure and old-source/failure
preservation. This is an explicit limitation, not retroactive alteration of old
qualification.

**Synthetic and actual evidence separated.** Full engineering rehearsal uses
real in-process memory with fabricated model/process records; its second
eight-lineage sequence is shared same-input replay, not a second experiment.
Actual lookup groups40177 and40181 each exited0 without TERM/KILL, with two empty
censuses separated0.14968391600996256s and0.1481149160536006s respectively.
Those two real closures do not establish future160-segment or Qwen behavior.
The two28-test publication suites validate opaque corpus custody, not scientific
numeric truth. Shared replay, source-backed counters, endpoint digests and
sampled cooperative resource supervision remain limited evidence.

All prior scientific limits remain: screened finite two-fact task, coupled
offset/order/tape, conditional formal laws rather than instantiated adaptive
guarantees, strong ordinary-memory controls allowed to win, UNKNOWN guesses
counted, and conservative symbolic bypass weaker than optimal partial-information
logic. No learning/transformer superiority or hypothesis support follows from94
fixtures or the repaired locator. Earlier SH06/RR01/SmolLM/Qwen contrary evidence
is unchanged.

## Recommendation and independence

Recommend a distinct accepting Decision for the exact12 source postimages and
saved custody, protected placement from verified clean registered main3b7219dc,
and prospective separate V2 registration/inert readiness only. No whole author
branch, scientific manifest extra, activation sequel or scientific run follows
from engineering PASS alone. Actual V2 launch still needs exact accepted
main/source lineage and CONTRACT/PREREG/SOFTWARE, separate executor/claim,
immutable result custody, independent RESULT and distinct terminal Decision.

Reviewer fresh-lm-core-software-referee is distinct from author/producer, with
prior shared review context and the missed locator defect explicitly disclosed.
This review used source and saved evidence only: no tests, runtime/locator/model
calls, tape generation, learner replay, cache mutation, source edit or main move.
No old claim reset, retry, formal/registry/rung/architecture, physical oscillator,
infinite-learning, intelligence or real-time credit is granted.
