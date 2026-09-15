# RR03-B2: semantic memory and restart engineering contract

Frozen before implementation or execution. This is one bundled engineering
qualification, not a model pilot, learning result, scientific comparison, Lean
proof, or closure of all RR03-B obligations. Its parent is the accepted RR03
language-memory design and unchanged A world/bank plus B1 controller/missions.
No Foundation proof source, accepted helper, old result, or authority changes.

## Information and semantics

A public, finite schema enumerates rooms (1–32), people/items (1–64 total), and
directed edges. Role vocabularies are disjoint canonical names. Keys are entity
locations, directed passage openness, and room restrictions, at most 512 keys.
The complete schema/config is charged inside every persistent checkpoint.
Values encode unknown=0, false=1, true=2, rooms=3+index. Every code bit in the
bank arm is learned/read by the unchanged B1 sampled controller; no exact value
cache, sign shortcut, teacher readout, or silent stale fallback is permitted.
Unknown is distinct from false; negation preserves unknown and rejects rooms.

Closed JSON expressions are literal, negation, and a reference to a typed key
at current time, an absolute timestamp, or a nonpositive relative delta. Keys
may contain reference-valued subjects/objects. Names and relation-specific value
types are validated. Syntax/ambiguity errors reject the operation; a valid
unknown reference in an assignment writes an explicit unknown tombstone if its
destination key resolves. An unknown destination cannot select a key or write.
References resolve only against the arm's own paid memory before the write.
No evaluator table, history, truth, query cohort, seed, label, or future event is
available to the resolver. Grammar abstention is not repaired with an oracle.

Effective observation times are exact integers 0..2^31-1 and strictly increase
within a learned checkpoint; tied/backdated observations are rejected atomically.
The boundary excludes late-arrival correction: a correction is a new event.
Queries supply a public current time at least the retained clock; historical
references cannot request its future. Unknown negative-time history abstains.
Expressions have depth at most 8 and at most 64 memory reads per operation.
Explicit reset returns the initial state. Disabled learning persists nothing,
including clocks, knownness, indices, or values; actual bank proposals still
execute and are charged. Empty/context-only retains no facts.

## Competing implementations and accounting

All arms receive the same typed information and semantic/planning code. Byte
budget includes canonical schema/config, headers, keys, timestamps, flags,
history indices, and values. Transient tapes, derived embeddings, Python heap,
transport and sampled process RSS are additional reported costs, not free
persistent storage. Controls are not forced through the substrate cue map and
receive no artificial padding or dummy endpoint work.

- **Sampled bank:** B1 current channels for every key and bounded history-ring
  channels; each channel contains all value bits. Each ring slot has a paid
  uint16 key and uint32 timestamp, but no exact value. Current queries read
  current channels; historical queries select the latest retained own-key slot
  not after the requested time. Slot reuse updates the same learned channels.
  B1's exact paid knownness and this exact paid key/time index are disclosed
  indexing aids, not learned values. History slots 1..512; dimension 1..4096,
  support 1 or 4, and total bit atoms at most 65536.
- **Update-aware exact KV:** compact exact key/time/value records; evict the
  oldest nonlatest version first, then oldest latest record if required.
- **Temporal lexical retrieval:** compact typed event documents, role-prefixed
  subject/relation/object tokens, temporal filtering and latest best lexical
  match. This is typed lexical retrieval, not a claimed semantic vector model.
- **Associative attention:** retained timed key/value slots; latest eligible
  record per key, genuine normalized softmax over fixed 32-dimensional hashed
  key embeddings, temperature 12, categorical weighted vote above 0.5 else
  unknown. Own-key occupancy gates unseen queries. Records and configuration
  are paid; deterministic embeddings are computed transiently.
- **Recurrent delta state:** float64 matrix [value bits, dimension], fixed
  deterministic signed features of current/history addresses. Delta update
  w += (target - dot(w,feature))*feature/dimension, gain 1, clamp [-8,8].
  Read requires signed margin 0.25 on each bit, else unknown. Exact paid ring
  key/time metadata and current-knownness contain no values. This is external
  fast-state adaptation, not transformer weight training.
- **Empty/context-only:** no cross-operation facts.

Record arms use the same update-aware version eviction rule; ties are not
possible under strict event time. Their exact records may beat or tie the bank.
Serialization is canonical, bounded by the configured budget (at most 1 MiB),
strictly validated on restore, and includes all persistent adaptive state.
Invalid operations or exhausted capacity leave the checkpoint byte-identical.
No configuration is selected using results. Fixture parameters test machinery
only; a future pilot must freeze equal development-selection budgets separately.

Bank tapes come from a lazily generated OS nonce and domain-separated SHAKE256
counter expansions, with lazy flags masked to one bit. Nonce/counters and tape
digests are audit output, never persistent learner state or model input. The
worker accepts no random seed or tape override. Core tests may inject fixed
planted tapes, explicitly not fresh-sample convergence evidence. Pseudorandom
runtime tapes do not establish the formal independent endpoint-law premises.

## Restart and executed missions

Each client operation launches a fresh one-shot Python worker and reaps it
before returning. Its only protocol inputs are the charged checkpoint and one
current typed command. No transcript or model KV cache survives; PID, restored
checkpoint digest, output digest, transport, elapsed time and resource audits
are preserved. Use the accepted RR01 bounded process supervisor, at most 60s
per operation, fixed isolated Python import bootstrap, temporary empty cwd and
sanitized environment. This is a trusted same-user process boundary, not a
hostile filesystem/network security sandbox.

The worker imports no evaluator. A parent-only bridge owns the A World/B1
Engine, sends public body pose and a delivery goal, and executes each chosen
action as one B1 slot. Planner uses public topology and only its own memory for
locations/open/restricted facts; unknown constraints abstain conservatively.
Default-open evaluator edges are not silently taught: fixtures must supply
common observations. Common deterministic bounded BFS is disclosed symbolic
reasoning, not transformer reasoning. Every reached action is scored, terminal
failure/abstention stops and remaining slots fail; no successful prefix replaces
the planned denominator. A carried item's sensed location may be taught after
a valid action via the same counted write path, never from hidden world truth.
Replay binds initial evaluator state, interleaved typed observations and executed
actions. It is same-engine deterministic replay under trusted initial custody,
not an independent semantic oracle or authenticity proof.

## Frozen qualification and remaining work

One exact-donor engineering run via the accepted qualification transaction runs
the new semantic/memory/worker-mission test modules and all 76 accepted A/B1
regression tests once, with an outer 900s cap, 16 MiB stream caps and 20 GiB disk
floor. No compiler, model, package/network download, cache mutation, full CI,
parameter sweep, benchmark corpus, holdout, or scientific score is authorized.
No prequalification unittest execution or silent reroll. Static source inspection
is allowed. Failure stays red; at most one independently adjudicated correction.

Planted census: typed codec bounds; duplicate/extra fields; reference chaining,
relative/historical lookup, unknown versus false/negation/tombstones; strict time
and transactional rollback; memory revision/current/history/eviction; exact byte
budgets/corrupt checkpoints; genuine attention and recurrent updates; B1 literal
read/write composition with fixed tapes, sampled costs and disabled persistence;
checkpoint-only distinct-PID restarts, reset/no-write/mismatched histories; real
closed-loop pickup/move/delivery and invalid/unfinished mission tails; replay
tamper rejection. Planted positives and negatives certify interfaces, not
comparative effectiveness or language necessity.

Independent SOFTWARE review and distinct terminal Decision bind exact source
inventory and custody before local-main activation. No remote push or blanket
branch merge. Remaining RR03-B sampled overlap/margin formal bridges, full
runtime refinement, wider capacity/fresh-law limits and the separately frozen
transformer pilot remain open; this pass cannot silently close them.
