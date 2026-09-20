# B13 prospective clarification — before implementation or outcomes

Contract `731d68d5b816f9e4c6c3b52d72889f5ef6ee7447` remains immutable.
The independent initial design attack found missing exact hash/innovation
recipes and ambiguous wrapper/resource accounting, not an algebra or census
contradiction. This clarification is committed BEFORE any implementation,
compiler, source fixture, evaluation cue/label derivation or performance run.
It uses the contract's one correction allowance for the design review; it does
not reset a failed experiment or consume an empirical attempt. No outcome has
been observed. These are prospective disambiguations, not a positive result.

## Exact unscreened bytes

Let D be ASCII `RR03-B13-evaluation-v1` for lineages0..3, or the disjoint ASCII
`RR03-B13-fixture-v1` for planted source fixtures. L is lineage as four-byte
unsigned big-endian; K is key/slot as two-byte unsigned big-endian. The cue hash
is SHA256(`RR03-B13-cue-v1\0` || D || `\0` || L || B || K), with B one ASCII byte
`C` or `H`. The first sixteen digest bytes, in order, select +1/4 if their low
bit is1 and -1/4 otherwise. The initial value hash is SHA256(
`RR03-B13-label-v1\0` || D || `\0` || L || K); its first byte modulo8 is the
initial label, with the frozen pass increment3*e modulo8. No hash/rank/label
inspection, seed replacement, favorable subset or alternate extraction.

SH06 uses the unchanged B2 `Tapes` generator: a fresh secrets-generated32-byte
nonce for each observation/query operation, original `RR03-B2-tape-v1\0`
domain, nonce and eight-byte big-endian tape counter, SHAKE256(size), each lazy
flag byte at offset0 mod3 masked by1, and the existing SHA256 tape-chain audit.
Use its original full eight-round training-tape envelope; report generated and
consumed bytes, read/train endpoints and coordinate saturation refusals. No
PRG uniformity/independence theorem follows from the recipe.

Fresh-process equality checks use a PUBLIC deterministic read-only nonce:
SHA256(`RR03-B13-restore-v1\0` || L || arm ASCII || `\0` || tick uint16BE).
Both same-checkpoint readers start the original tape generator with that nonce
and counter0, and receive the identical ordered query requests. This is an
equality test, not another performance sample or observation replay. Normal
performance tapes do not use this deterministic nonce. The fresh-process read
request contains checkpoint, queries and this nonce only, never prior labels,
observations, evaluator maps or reconstructed state from replay.

## Wrapper and admission meanings

Zero-write computes projected candidates but suppresses learned-coordinate
commits. It reports no bank admission and creates no new current key or history
tag; clock/expiry still advance. It stores no answers. Reset clears the COMPLETE
learned state, keys, tags and clock after observation16 and before all its
queries, preserving fixed configuration only. Mismatch replaces each supplied
value with value XOR1 before the same projected learner; score against original
attempted truth. These nulls have no outcome-conditioned timing or exceptions.

SH06 current/history attempts call unchanged B1 `observe` three times, one bit
at a time on an immutable temporary C.State; a wrapper bank commits after all
three valid calls and checkpoint/bound checks. Coordinate saturation is still
the original primitive's no-change branch and is fully charged/reported. It
does not imply wrapper refusal or target acquisition. No projected innovation,
certificate, margin or own-answer preservation gate is added to SH06. Do not
let a partial three-bit candidate survive a failed bank attempt. A primitive
exception is a failed run, not a selectively refused learning example. Current
and history wrapper commits remain independent, and history starts from the
post-current bank. This SH06 baseline shares one128-coordinate physical bank
across both namespaces, as prescribed by the old B1 cues; linear arms use their
declared separate banks. The matched linear-delta arm, not this geometrically
different baseline, is what isolates projection's contribution.

All wrappers enforce the common32KiB complete checkpoint ceiling. SH06 retains
its original integer bound32768, not the linear absolute32/128-bit bounds.
KV retains current answers and chronological observed records up to the full
byte ceiling: it is not capped at eight keys or four records. If needed it
evicts the oldest chronological record first, preserving latest current records
when they fit; all such costs/evictions are reported. No answer compression or
allocation policy is selected after results. Planted nine-key overload is a
linear-capacity test, NOT evidence that KV must refuse the ninth key.

## Precision, workspace and cost fence

The single50,000 rational-operation/comparison budget covers both bank attempts,
Gram-Schmidt, target projection, all original-cue certificate checks, candidate
construction, gain/headroom checks, and discarded candidates. Never reset it
between banks or after a refusal. Metadata scans, serialization bytes, rational
validations and checkpoint costs are reported separately, not called free.
The128-bit check is on reduced stored/returned rational numerators and positive
denominators; binary rational arithmetic can temporarily use257-bit integers.

Report a conservative, shape-derived peak rational-slot bound including the
simultaneous old memory, working clone, candidate matrices, protected basis,
residual/normalized directions, readout/certificate vectors and live scalar
temporaries. It must be at most4096; it is an upper-bound reservation, not an
exact Python object census. Count actual rational operations and record the
reservation separately from measured process RSS and canonical bytes. There
is no claim that rational-slot bytes are total Python or sampler memory.

In addition to the normalized direction identities, save original protected
cues, the constructed orthogonal basis and squared norms, the unnormalized
residual v0, and its energy. Verify <c,v0>=<v0,v0>, all basis orthogonalities,
all original-cue residual orthogonalities, and reconstruction from c minus its
basis projection. This prevents a normalized arbitrary vector from borrowing
the innovation-floor/gain bound. A malformed certificate is FATAL, never a
low-energy refusal or another construction attempt.

The native driver must save every refusal and resource failure, keep the full
frozen query denominators, and distinguish admitted metadata from actual
acquisition. The standalone rational Lean certificate consumer proves its
exact finite statement; source/trajectory audits must check the runtime's
actual certificates. No whole-Python, Gram-Schmidt, Gibbs, oscillator, physical,
general-learning or milestone-completion promotion is licensed by this note.
