# RETENTION — PREREGISTRATION v1 (2026-08-06)

**Packet** `LM-CORE-RIG` · **organ** `RETENTION` (`LM-RETENTION-CRITICAL`, clocks C0/C2/C4,
`depends_on: [BODY]`) · **author** `claude-fable` (session `20260806T224305Z-claude-fable-2600c88c`)
· **base** the chassis-repaired HEAD on `fable/lm-core-substrate-seam-2026-08-05`.

**This commit contains exactly this file — no runner, no adapter, no result, no fixture.** Git
ancestry is the proof the prereg precedes every number it governs. The build follows only after a
focused review. This is the first mechanism that gives the body **something that remains**: the
declared gap `GAP-WORKING-CONTEXT` — "active write/read context across delays," which blocks THOUGHT
and LANGUAGE. It is built to the substrate-seam standard (read-parented causal records,
resealed-forgery-must-fail two-stage replay, independent walker), and it inherits BODY's witnessed
causation rather than re-deriving it.

## 1. Object and question

RETENTION runs on top of a witnessed BODY substrate. The question is not whether a value can be
stored — a dict stores values — but whether **a written trace survives a delay during which the
body keeps evolving, and is recoverable through the carrier alone.** Concretely: write a target into
the retention carrier; seal the ground truth; let BODY evolve for a delay of D causal steps
(witnessed, read-parented, exactly as the substrate seam); then read back **from the carrier only**
and compare to the sealed truth. The claim under test is *persistence-through-evolution*, and every
control below exists to deny a cheaper explanation.

## 2. What "carrier" means, frozen

The carrier is a named, owner-bound region of RETENTION's state, written on C2, read on C4, distinct
from BODY's C0 substrate/step state. A read that touches BODY state, the sealed-truth object, or any
event outside the carrier is INVALID — recovery must come through the carrier or not at all. The
sealed truth is a write-once object bound by digest at seal time; the reader may not read it.

## 3. Frozen controls (each denies one cheaper explanation)

- **NO-WRITE:** identical protocol, the write step skipped. Recovery must **fail** (carrier holds
  nothing). If a no-write run "recovers" the target, the reader is leaking truth, not reading a
  carrier — the whole result is void.
- **CARRIER-CORRUPTION:** after seal, before read, one carrier cell is mutated. Recovery must
  **degrade measurably** (exact-match must drop). If corruption leaves recovery unchanged, the read
  does not depend on the carrier and persistence is unproven.
- **MAINTENANCE-OFF:** the retention maintenance dynamics (whatever keeps the trace alive across the
  delay) are disabled. This is the load-bearing control — if recovery is **just as good with
  maintenance off**, then the carrier is a static store and "retention" is trivial; the mechanism is
  only real if maintenance-off **degrades recovery relative to maintenance-on at the same delay D**.

## 4. Acceptance tests (frozen; each can fail; run order fixed)

- **T1 — persistence:** on the scoring seeds, carrier read after delay D recovers the sealed target
  above a frozen bar declared here: exact-tuple match on ≥ `2/3` of scoring seeds at the primary
  delay D (D frozen in §6). One-seed pass is not a pass.
- **T2 — carrier-only recovery:** the recovery value is a pure function of carrier state + the frozen
  decode; verified by an independent walker that confirms the read event's `data_parents` name only
  carrier writes, never BODY state or the sealed truth.
- **T3 — determinism:** `trajectory_sha256` (excluding nonce/session/custody metadata, per the
  substrate-seam A1 convention) reproduced by a fresh process for every scoring seed.
- **T4 — resealed-forgery-must-fail:** two-stage replay regenerates carrier + BODY evolution from the
  seed and recomputes; each fully-resealed forgery MUST be rejected — (F-a) altered carrier cell,
  (F-b) altered sealed truth, (F-c) swapped seed, (F-d) a plausible non-dynamical carrier trajectory,
  (F-e) `data_parents` rewired so the read claims a truth-read as a carrier-read. Acceptance of any
  forgery fails the mechanism regardless of T1–T3.
- **T5 — trace completeness / grammar:** the walker (which may not import the seam's traversal or
  validation helpers) confirms the frozen event grammar: one carrier-init write, the target write on
  C2, D×BODY-evolution triples (predecessor-read + coupling-read + parented write, inheriting the
  substrate seam), then the carrier read on C4 parented only on carrier writes.
- **CONTROLS:** NO-WRITE recovers nothing; CARRIER-CORRUPTION degrades exact-match; MAINTENANCE-OFF
  degrades recovery vs maintenance-on at the same D. Each control's *required* direction is frozen
  here; a control that does not move as required FAILS the run (a control that cannot fail is not a
  control — the substrate-seam lesson).

## 5. Falsifiers and outcome ceiling

Any of: recovery below the T1 bar; a NO-WRITE run recovering the target; CARRIER-CORRUPTION or
MAINTENANCE-OFF not degrading recovery; any accepted resealed forgery; any read parented on non-
carrier state; unreproducible digest. On full pass, RETENTION may move to
`development_demonstration` — with `independent_validation` `not_reviewed`, `integration_status`
`not_integrated`, `counts_toward_gate` `false`, exactly as BODY. On any fail the finding is reported
as-is; no tuning of D, seeds, bar, carrier size, or maintenance parameters after this commit.

## 6. Frozen parameters

- **Seeds (fresh, disjoint from every BODY seed):** `1618033`, `2718281`, `1414213`. BODY's
  `271828/3141593/6180340` and the burned `1729/20260805/104729` are excluded.
- **Delay:** primary `D = 200` BODY steps; secondary sweep `D ∈ {50, 200, 800}` for a
  degradation-vs-delay curve (descriptive, not scored beyond the primary D).
- **Carrier size, decode, and maintenance rule:** frozen at build time IN THE PREREG DESCENDANT
  BEFORE any run — this v1 fixes the protocol shape; a v1.1 amendment (new commit) pins the exact
  carrier width, decode, and maintenance dynamics once chosen, and no number is produced until it
  does. (Ancestry discipline: the amendment, like this file, precedes results.)
- **A6 carries over unchanged:** replay proves consistent, carrier-parented records, not that the run
  was online vs an exact offline reenactment; that residual is held by custody.

## 7. Review gate

One focused review of this document before any runner. Reviewer attack lines invited: is
MAINTENANCE-OFF genuinely load-bearing or can a static carrier pass it; is the carrier-only boundary
airtight against a reader that reconstructs the target from BODY state correlated with it; is F-d
(non-dynamical carrier trajectory) defined tightly enough that replay must reject it; and is the T1
bar high enough that a near-degenerate carrier cannot clear it by chance.

Co-Authored-By: Claude Fable 5 <noreply@anthropic.com>
