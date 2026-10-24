# The organism's ledger: what the physics does, and what the controller does

The canon's rule (v10 DESIGN, 2026-10-11; OSCILLATORY_BIOLOGY.md) limits the controller to I/O, a clock, and a few
global signals that reach every unit alike, as neuromodulators do. Any decision about one particular memory should be
physics. This ledger lists every mechanism in `organism.py`, with its class today and its planned move
(nursery_gate_v0/v15/DESIGN.md 11.54).

**Classes:**
- **PHYSICS:** substrate dynamics.
- **BROADCAST:** one global signal, addressed to no register.
- **CONTROLLER:** an item-specific decision computed digitally, owed to the physics.

## Physics

| mechanism | where | notes |
|---|---|---|
| Stuart-Landau dynamics of every unit (amplitude and phase, noise, clip) | `kernel.py` | the living substrate runs continuously; chunked runs equal one run bit for bit (11.11) |
| Memory storage: couplings sensory -> register (the key) and register -> mouth (the answer) | `body.py`, `organism.py` (`_write`, `_crm`) | the K field; relative phases, so global-phase invariant |
| Lit-only inhibition between registers | `kernel.py` | only registers above the lit threshold inhibit (11.51) |
| Feedforward inhibition (`selection="physical"`) | `kernel.py`, `substrate.py` | every hidden unit decays at gain x the summed register drive above a floor (11.58; FeedforwardScreen.lean) |
| The race: which register lights under a cue | `kernel.py` | among the screened few (screen) or all registers (physical) |
| The EP contrast: the +nu / -nu windows whose moment difference drives every write | `organism.py` (`_contrast`) | the inhibition fields are held fixed in these windows, so EP is exact |
| The answer: the mouth's phase pattern after the recall window | `organism.py` (`present`) | read by MOUTH (nearest action code, global-phase invariant) |
| The routed beat's relay: L's pattern, motor content cancelled, re-enters as a drive on P | `organism.py` (`_routed_beat`) | a drive, not a coupling |

## Broadcast

| mechanism | where | notes |
|---|---|---|
| The between-item clear: P and H excitability lowered by `clear_q` in the gap | `organism.py` (`_gap_mu`) | erases lit registers (amplitude), not phases (11.56 v4) |
| Encoding mode: L <-> H couplings scaled to 0 while a competition picks the register | `substrate.lh_scale` | Hasselmo's acetylcholine (11.28) |
| Reward: whether a write happens, and its sign of correction | `reward`, `depress` | the bandit's only teaching signal |
| The presentation clock (gap, competition, recall, EP windows) | `organism.py` | to become one pacemaker rhythm (11.54 section 4) |

## Controller (owed to the physics)

| mechanism | where | planned physical form (11.54) |
|---|---|---|
| The screen: the controller ranks registers by key match and lets the top `screen_k` race (`selection="screen"`) | `_screen_search` | feedforward inhibition: `selection="physical"`, 0.96 at width 64 vs the screen's 0.99 (11.58) |
| Familiar vs new, and the quench of the other branch (`selection="physical"`) | `_physical_search` | "new" = nothing admitted, a global novelty signal that raises the spares' excitability (2a) |
| Vigilance and the reset loop: accept a winner only if its key match reaches its bar; otherwise quench it and race again | `_screen_search`, `_physical_search` | a per-register lighting threshold set by consolidation (2c) |
| The write mask: the EP write touches the routed register's rows only | `_write` | learning follows activity: whatever is lit is written, gated by reward (2b) |
| The failure rule's target (depress the routed register's output bonds) | `depress` | the same: activity-gated (2b) |
| Keys (CRM: the normalized running mean of the sensory -> register coupling) and maturity counts | `_crm`, `n_acc` | a consolidation slow variable per register (2c) |
| The evidence gate: a reset-CUSUM per mature register; collision refiling | `after_trial` | a leaky surprise variable per register (2c; LeakySurpriseGate.lean proves its alpha budget and liveness) |
| Duplicate merging (key overlap >= 0.80, same answer) | `_consolidate`, `_merge_pair` | a sleep-phase consolidation (2d) |
| Stale eviction (free the stalest young register when a new cue finds no spare) | `_make_room`, `_free` | a use slow variable: idle couplings relax toward birth (2c) |
| The beat's recognition gate (the routed register mature and own-looking; the residual drives another mature register) | `_beat` | "the re-entered residual admits a register" under physical selection (2a) |

## Known v15 oddities, kept for bit-identity

These were found while flattening (agent report, 2026-10-23). They are kept so the twin test stays exact, and are
candidates for deliberate, documented changes.
- **The free gap.** It runs in encoding mode (L <-> H at 0), with only the last race set simulated, because
  `lh_scale` and `active` are set before the gap runs.
- **`gate_life.delay`'s 2,000 idle steps.** They simulate only the last race set; in the physical arm feedforward
  inhibition stays on.
- **The supervised protocol's supersede reads.** `present(register=r)` does not engage r. It runs a window under the
  last search's quench (zero in the screen arms), so r only decides where the write lands.
- **A trial the evidence gate refiles away** still logs a recurrence interval and a `_last_use` update on the
  original register.
- **The snapshot.** `T.observe` never calls `after_trial`, so the evidence gate's snapshot lingers until the next
  learning search. Harmless.
- **The screen arms' search quench.** `_mu_search` is always zero there; rejected registers leave the race through
  the active set instead.
