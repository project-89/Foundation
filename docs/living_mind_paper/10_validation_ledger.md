# Part 10 — The Validation Ledger

*The spine of trust. Every frozen-token verdict of the program era, negatives and wins at equal
dignity, each anchored to the commit that recorded it. The commit shas ARE the provenance: a claim
here that cannot name the sha that froze it is not in this ledger.*

---

## 10.0 How to read this ledger

A research program earns trust two ways: by what it proves, and by what it lets go of. This part is
the second ledger — the running record of every claim the program committed to *before* it knew the
answer, and what the answer turned out to be. The discipline that makes it load-bearing is simple and
was enforced mechanically throughout:

- **Pre-registration with a frozen token.** Before a verdict run, the observable and the decision rule
  were written down and git-committed. That commit is the *gate*. The run fires against it; the token
  it returns (a short ALL-CAPS verdict string) is recorded verbatim, never relabeled. A NULL is a
  result and keeps its dignity.
- **Provenance on every number.** Each row cites a commit sha or a `file:line`. Numbers in this ledger
  were run, not remembered.
- **The tier vocabulary, never rounded up.** Every claim carries exactly one tier:

  | tier | meaning |
  |---|---|
  | **PROVEN-KERNEL** | a Lean node whose axiom basis is ⊆ the blessed three, no `sorry`; machine-checked by `ci/check.sh` |
  | **PROVEN-PAPER** | a rigorous derivation with pinned citations; not machine-checked end-to-end |
  | **MEASURED** | a frozen-token verdict from a pre-registered run; cite the commit |
  | **DERIVED** | composed on paper from proven/measured pieces |
  | **CARRIED** | standard physics imported and named (not re-derived) |
  | **HYPOTHESIS** | a named open link |
  | **REFUTED** | killed by a frozen FAIL; cite it |
  | **IN-FLIGHT** | gate committed, verdict not yet fired; cite the gate commit |

**Shared notation (used throughout).** Phases `θ_i` on the circle; coupling `K_ij` (learned,
symmetric); noise `D` (the program temperature; `β = K/D`, LT-18); `K_BKT = 2/π ≈ 0.6366` in program
units; `τ* = R₀(K_BKT) = 0.30320246`; `R₀(K) = I₁(K)/I₀(K)` (von Mises mean resultant); order
parameter `r`; capital `Ĉ = I_φ·ρ`; Kuramoto/XY energy `H = −Σ K_ij cos(θ_i − θ_j)`; EP nudge strength
`β_n` (symmetric ±); Fiedler value `λ₂`; QLRO = the critical quasi-long-range-ordered phase.

**The founding discipline, stated once.** The program's own conclusion is that *the ladder is sound
because of its gating discipline, not because any substrate thesis is established*. This ledger is that
sentence made auditable.

---

## 10.1 THE COMPLETE TABLE — every frozen-token verdict of the program era

Ordered by theme, not by date. Each row: the claim · the frozen token · the date · the gate/result
commit · what it licenses or kills. Read the negatives first — they are why the wins are believable.

### A. The keystone & routing negatives (the hardest-won honesty)

| # | claim tested | frozen token | date | commit | what it licenses / kills |
|---|---|---|---|---|---|
| N1 | z=4 is the capital-maximizing coordination (`Ĉ = I_φ·ρ` has an interior max at z=4) | **FAIL — capital-max REFUTED** | 2026-07-06 | `d99f099` (gate `b2b156b`) | **KILLS** the capital-maximum form of z=4. `sign(∂Ĉ/∂z)=+1` at every step ⇒ `Ĉ` is monotone-increasing in z; the maximizer is z→∞, never z=4. bcc(z=8) tops both panels; z=4 loses by ~100σ (Δ=−0.1257, σ_Δ=0.0011). **Leaves untouched** the structural z=4 (proven) and **names** the constrained-ascent form as the live hypothesis. |
| N2 | the critical fixed-K substrate content-routes (attention's computation) | **ROUTING-FAILS** | 2026-07-06 | `7560544` (prereg `ROUTING_EXPERIMENT_PREREG`) | **KILLS** "fixed symmetric-cosine Kuramoto routes." Interaction isolator = +0.015 ≪ margin 0.225; crit(EP) 0.133 vs ord/dis 0.126 ≈ chance 0.125. The memory-only ESN succeeds on memory (0.663) but fails routing (0.157); attention oracle routes perfectly (1.000). **Licenses**: routing needs a substrate-level mechanism, not a decoder. |
| N3 | a richer readout (winding/PLM/Fiedler) recovers routing from the representation | **SUBSTRATE-NOT-READOUT** | 2026-07-06 | `9b9b6d9` | **KILLS** "just build a better readout" for computation. Best structured readout 0.155 vs flat-MLP 0.119 (Δ=+0.036 ≪ 0.15 margin; witness FAIL). Routing information is *not in the representation*. **Triangulates** with N2 from the opposite direction — two instruments, one answer. |
| N4 | EP matches BPTT on the recurrent temporal-credit vehicle | **BRANCH 4 — EP UNDERPERFORMS** | 2026-07-04 | `e76f4c5` (gate `4c68470`) | **KILLS** "EP ≈ BPTT on recurrence" at this scale; a pre-registered NEGATIVE, stable across all leave-one-out seed subsets. EP 0.637 < BPTT-oracle 0.720 ≫ zeroth-order 0.205. **Localizes** the deficit to backprop-through-time on the carry (§C2 confirms the equilibrium gradient is exact). |
| N5 | capital maximization selects the crystallization coordination (interior optimum exists) | **REFUTED (monotone Ĉ)** | 2026-07-06 | `d99f099` | Same run as N1, reported as its own diagnostic: `Ĉ` monotone in z means *no interior optimum of the capital functional exists at all* — the mechanical reason N1 fails. This is the pre-committed active-set diagnostic, not post-hoc. |

### B. The harmonic / temporal nulls (the "physics of things that stop")

| # | claim tested | frozen token | date | commit | what it licenses / kills |
|---|---|---|---|---|---|
| N6 | temporal credit is a smooth holonomy (π₁); learning without backprop | **REFUTED-with-redirect** | 2026-07-04 | `702a26f` | **KILLS** the no-backprop conjecture: the cross-block gradient IS the adjoint = BACKPROP (`cos = 1.0` to 4e-16). **Redirects**: the real carry memory is a *discrete basin flip* (π₀), not a smooth π₁ holonomy. A same-value/wrong-object catch (§10.3). |
| N7 | a T>0 basin makes dead credit locally readable (Goldilocks barrier) | **NULL** | 2026-07-04 | `cee3bff` → `60e3e1e` | The tension survived its OWN pre-registered falsifier: no locally-readable resurrection at any temperature; no Goldilocks barrier. Basin-credit-T NULL. |
| N8 | an ω-restored vehicle forms clean harmonic (limit-cycle) memory on generic coupling | **NULL-by-CHAOS** | 2026-07-04 | `9c3ed0f` → `6936df8` | The reframing's *math* is right (ω = harmonic form, β₁ = 253); the *physics* on a generic spin-glass W gives chaos, not a clean limit cycle. **Leaves open** clean cycles at CRITICALITY / structured learned-K — a labeled hypothesis, not a rescue. |
| N9 | criticality-held EP closes the temporal-credit carry gap | **AMBIGUOUS (gap essentially unchanged)** | 2026-07-05 | `44b2b07` | Holding the vehicle at the edge did NOT decisively close the EP–BPTT carry gap (ratio 0.900, gap 0.058, seed-flip). **Real finding inside the null**: the *sign* of the carry mechanism reversed. Needs the fast-settle build to afford more seeds. |

### C. The instrument-regression negatives (the clean-rig standard was BOUGHT here)

| # | claim tested | frozen token | date | commit | what it licenses / kills |
|---|---|---|---|---|---|
| N10 | edge-memory: durable scale-free memory exists in the critical phase (v1 run) | **NULL as frozen** | 2026-07-05 | `3795c19` | The frozen adjudicator returned NULL (zero POWER tokens certified). **Recorded, not relabeled** — but the referee showed the sole failed tooth (decade-stability) is *estimator-bias-dominated*: a true power law fails it at these exponents. **Licenses** the v2 mandate (unbiased instrument). The honest NULL that turned out to be an instrument artifact. |
| N11 | edge-memory Column B: the marginal window contains 2/π (bare-wall placement) | **JUMP-ELSEWHERE / window excludes 2/π** | 2026-07-05 | `a4dfd2c` (pre-rows) → `5f53977` (v2) | **CONFIRMED the banked prediction exactly**: β=2/π is disordered BULK (r≈0.025); the marginal window onsets at the lattice's own bare BKT β_c≈1.12. **Kills** the naive bare-2/π wall; **surfaces** the bare-vs-renormalized RG bridge as THE open question (§10.3 catch #6). |
| N12 | [H-STIFF] holds directly: frozen-PLM `K_eff` = the vortex stiffness in-band | **H-STIFF-VIOLATED as frozen** | 2026-07-05 | `6a7c359` | The direct check found ANNEAL at 2.5% vs the ±2% band. **Recorded as frozen**, layered honestly: CONSOLIDATE in-band (0.9933), a rising size-trend, the pre-disclosed ~2% geometric floor as the suspect. Later EXPLAINED (see W12, §D) — kept here as the honest FAIL that the lemma then accounted for. |

**The named methodology behind N10–N12 — the CLEAN_RIG standard.** Two artifacts of the parent
program are carried in this ledger as *withdrawn evidence*, at equal dignity to any verdict:

- **EXP-96 — WITHDRAWN.** The headline "L1 is the mind" demonstration was retracted as an artifact; a
  position-symmetric coupling rebuilt a leak that let information route around the substrate rather
  than through it (`LIVING_MIND_MASTER_HANDOFF.md:2450`). Its withdrawal is *why* the EP vehicle (N4)
  was designed as a recurrent Kuramoto, NOT a position lattice.
- **EXP-103 — CONFOUNDED.** The −44% TinyStories PPL win was traced to window-unigram discriminability
  on a narrow vocabulary, not to substrate computation (`:2451`). Its confound is *why* every Phase-3
  rung of the roadmap requires held-out sets and n-gram/transformer controls (the moving-stream leak).

These two retractions define the **CLEAN_RIG_STANDARD**: causal mask, held-out set,
n-gram/transformer control, memory-dissociation. Every MEASURED row above was run under it. The
standard was not free — it was bought with EXP-96 and EXP-103.

### D. The wins (earned against the negatives above)

| # | claim | frozen token / tier | date | commit | what it licenses |
|---|---|---|---|---|---|
| W1 | edge-memory Column A: algebraic (scale-free) memory in a marginal critical (QLRO) phase | **MEMORY: CONFIRMED** | 2026-07-05 | `5f53977` (gate `20039d7`) | β=1.12/1.30/1.60 POWER-MARGINAL 3/3 on fresh seeds {101,102,103}, with a bidirectionally-calibrated estimator (certifies ground-truth power incl. α=0.04, rejects all decoys + spin-glass). **The durable-vs-differentiable tension is NOT a law**: a phase where durable + smooth + long coexist. The "third kind" of memory. |
| W2 | the Nelson–Kosterlitz universal jump sits at the reference lattice's OWN edge | **JUMP-AT-EDGE-CONFIRMED** | 2026-07-05 | `cd4cc04` (gate `053bda1`) | β_c^WM = 1.109; per-L β*(L) = 1.072/1.094/1.087/1.092 (stable, all four sizes); g_∞@β_c = 0.668 vs 2/π = 0.637 (within tol, WM log-corrections at finite L); 20/168 cells censored by the stationarity gate. **The renormalized 2/π is measured fact at the transition** — the RG bridge now has a measured target span. |
| W3 | the bare↔renormalized stiffness gap IS the sum of derived terms | **L1-LEMMA-VERIFIED** | 2026-07-05 | `821ed31` | [H-STIFF] EXPLAINED-AND-QUANTIFIED, not violated: N12's 2.5% is accounted for by named terms, not a broken link. **Repairs** the appearance of the frozen FAIL without relabeling it. |
| W4 | the last import decomposes: 2/π = (angular integral π) × (codim-2 factor) | **2/π DECOMPOSED (92→95 nodes)** | 2026-07-06 | `ea78621` | π = the angular integral (lattice-independent, measured); 2 = codim-2 of the U(1) winding (**PROVEN-KERNEL**). The two remaining imports reduce to ONE geometric fact: d=3. |
| W5 | EP's equilibrium gradient is exact | **EP parity, cos=1.0** | 2026-07-04 | `e76f4c5`; toy `EP_KURAMOTO` | On the vehicle, `cos(ĝ_EP, ĝ_implicit) = 1.0` to 10 digits (toy: 0.99999995). The theorem is confirmed *inside the same run* that refuted the practical bet (N4) — the apparatus reports both faithfully. |
| W6 | the critical-slowing settle wall can be cut under the proven bias bound | **FAST-CERTIFIED-CONFIRMED** | 2026-07-06 | `12e8fb5` | Median 2.42× cut via rank-1 Fiedler deflation; measured truncation bias 7–28× *under* the proven bound. **Licenses** the Pi demo and makes the certified settle affordable. |
| W7 | the substrate's memory task is partly a readout problem | **MEMORY_CTRL = PARTIAL** | 2026-07-06 | `9b9b6d9` | The theory-designed winding/PLM features DOUBLE the flat-MLP baseline (0.252 vs 0.122, witness PASS) but miss the 0.15 margin. **Half-right**: for MEMORY the flat MLP was discarding recoverable signal; for ROUTING (N3) nothing was there to recover. The autopsy splits cleanly. |

**The pairing that makes the wins credible.** W1 is believable *because* N10 was recorded as a NULL
first and the instrument regression was demonstrated end-to-end (the same battery reproduces v1's
false-negative under the old estimator). W2 is believable *because* N11 killed the naive bare-2/π wall
first, so the jump-at-edge is a measured renormalized object, not a name-match. W5 sits inside N4. The
ledger's shape — a NULL, then the instrument, then the calibrated CONFIRM — is the trust mechanism.

---

## 10.2 The nine-cert CI + the blessed three

Every PROVEN-KERNEL row above is machine-enforced. Every MEASURED-numeric constant is re-run on each CI
pass. This section names the enforcement so a reader can reproduce the gate.

**The blessed three (the entire classical axiom base the kernel is allowed to rest on).** A `proven`
node's axiom basis — computed transitively by `collectAxioms` in `Tools/GenViews.lean` — must be a
subset of exactly:

```
propext            -- propositional extensionality
Classical.choice   -- the axiom of choice
Quot.sound         -- quotient soundness
```

These are mathlib's standard classical foundation. Any *other* axiom in a proven node's basis (or a
`sorryAx`) turns CI red. The spine axioms of the substrate (`A_H`, `A_phi`, `A_a`, `A_K`, `A_bound`,
`G` — the honest modeling assumptions of `COHERENCE_FIRST_FOUNDATION.md`) are admitted only as nodes
explicitly tagged `kind := assumed`, never smuggled into a `proven` basis. Adding a line to
`AXIOM_ALLOWLIST.txt` is a reviewed, CODEOWNERS-protected event. Two negative tests
(`ci/negative_test.sh`, `ci/rung_negative_test.sh`) are themselves proven to fail — a sorry'd `proven`
node or a cross-rung leak turns the gate red.

**The nine numeric/empirical certs (Gate 4 of `ci/check.sh`; standalone numpy/scipy, no engine
dependency).** Each runs on every CI pass; each carries its own PASS assertion:

| # | cert | what it re-verifies each pass |
|---|---|---|
| 1 | `certs/R0_value/r0_cert.py` | `τ* = R₀(2/π) = 0.30320246` |
| 2 | `certs/clr_repulsion/repel_cert.py` | CLR bulk flow REPELS from K_BKT: drift +0.119208, slope +0.142782, well 2.7242 |
| 3 | `certs/alpha_readout/alpha_cert.py` | `1/α_BKT = 137.032` (honest: imported 2/π + selected z=4) |
| 4 | `certs/noise_band/noise_band_cert.py` | LT-03 noise band (24 rows; 5 CALIBRATED labels — "no free parameters" refuted) |
| 5 | `certs/bessel_ratios/bessel_ratios_cert.py` | 4/π EXACT; K_cross=8/π² EMPIRICAL 0.57%; R₀(K_cross)=3/8 not exact (0.073%); **keeps the two R₀ apart** (von Mises I₁/I₀ vs SO(3) a₁/a₀) |
| 6 | `certs/lt03_decalibration/decalibration_cert.py` | β_edge = 2/π root to ~2e-15; 39-row decalibration |
| 7 | `certs/annealed_extinction/annealed_extinction_cert.py` | the annealed-extinction bound |
| 8 | `certs/edge_memory_instrument/instrument_cert.py` | re-runs the frozen G2 bidirectional calibration battery (the instrument that certifies W1) |
| 9 | `certs/edge_verdicts/verdict_record_cert.py` | the frozen edge-arc verdict records match their committed tokens |

**The blessed three** are the axiom base; **the nine certs** are the numeric base. Between them, every
number in this ledger that could drift silently is re-checked on every commit. The kernel itself grew
**81 → 95 nodes** across the rigor-lock and temporal-lock waves (`1c22d7a` … `ea78621`), each headline
carrying `#print axioms` = the blessed three.

*Honest scope note: the axiom gate is machine-enforced locally; CI-on-remote (so the gate runs on
every push, not on self-reported discipline) is a named next action (Part 11, §11.6). Until then the
ON-CLOSE re-gate is self-reported.*

---

## 10.3 The same-value / wrong-object catalogue — a named methodology asset

The program's most productive standing guard. Seven times, a number or a word imported cleanly into a
derivation — and was the WRONG OBJECT. Every catch produced a *deeper* result than the naive claim.
This is not a list of mistakes; it is a methodology asset, and it is why the ledger keeps getting
harder to break.

**The rule (mandatory before any import into a derivation):** ask WHICH OBJECT it is —
*bare or renormalized · form or instance · static or dynamic · counter or recorder · point or phase.*

| # | the import | the naive claim (wrong object) | the correct object (the deeper result) | commit / doc |
|---|---|---|---|---|
| 1 | keystone **F-form** | the free-energy *form* is the *instance* selected at crystallization | form ≠ instance; the structural floor is a form-claim, the selection is a separate instance-claim | keystone freeze `b2b156b`; `Z4_KEYSTONE_VERDICT` |
| 2 | **holonomy = backprop** | temporal credit is a smooth π₁ holonomy learned without backprop | the cross-block gradient IS the adjoint (backprop, cos=1.0); real carry is a discrete π₀ basin flip | `702a26f`; `BRIDGE_TEST` |
| 3 | **skyrmion = energetic** | an SU(2) topological memory carries the credit | family-resemblance only: energetic, order-blind — not a topological invariant | `TOPOLOGICAL_ELIGIBILITY_TRACE`; `EDGE_MEMORY_PREREG:15` |
| 4 | **ω = chaos** | the harmonic form gives clean limit-cycle memory | the form is right (β₁=253) but the physics on generic coupling is spin-glass chaos, not a cycle | `9c3ed0f`; `OMEGA_VEHICLE_TEST` |
| 5 | **U(1)-vs-SU(2) winding** | the winding readout carries the same topological charge across gauge groups | different groups, different invariants; the U(1) counter is not the SU(2) recorder | `CANON_LOCK:76`; winding-readout design |
| 6 | **2/π bare-vs-renormalized** | sweeping a bare coupling through 2/π sits the transition there | 2/π is the Nelson–Kosterlitz *renormalized* universal jump (geometry-independent), NOT a bare critical coupling; the bare β_c≈1.12 is geometry-dependent | `a4dfd2c` → `5f53977` → `cd4cc04`; `EDGE_ADJUDICATION_SPLIT` |
| 7 | **attention 2/π ≟ Kuramoto 2/π** | our BKT 2/π is Geshkovski's transformer clustering threshold (value identity) | a STRUCTURAL RHYME only: vortex-unbinding *phase* threshold vs mean-field synchronization *point*; classical K_c = 2/(π·g(0)) is distribution-dependent, not universally 2/π | `ATTENTION_CORRESPONDENCE_PREREG:208` (caught at design) |

**The standing eighth (a persistent naming hazard, not yet a catch).** TWO functions are both called
"R₀" in the corpus: the von Mises mean resultant `I₁/I₀` (which enters α as `α_D = (I₁/I₀)⁴` at K=2/π)
and the SO(3) frame order parameter `a₁/a₀`. The `bessel_ratios` cert (#5 above) *deliberately keeps
them apart* precisely so this never becomes catch #8. Naming it here is the prophylaxis.

**Why this is the paper's most valuable asset, not its most embarrassing.** Catch #6 turned a
geometry-specific coincidence (a bare coupling that happens to equal 2/π) into a geometry-INDEPENDENT
anchor (the universal jump) — a *stronger* foundation for α, not a weaker one. Catch #2 turned a
speculative no-backprop conjecture into a precise, correct statement about where temporal credit
actually lives (π₀, not π₁). The right way to read a refuted headline: *nature answered the question we
asked, and the answer was better than the one we hoped for.* Seven times over, that has been literally
true. The catalogue is the reason a new reader should trust the wins in §10.1.D.

---

## 10.4 The frozen-token index (for auditing)

Every token in this ledger, alphabetized, with its gate commit — so any claim can be traced to the
commit that could have refuted it:

- **AMBIGUOUS (critical-carry)** — `44b2b07` (N9)
- **BRANCH 4 / EP UNDERPERFORMS** — `e76f4c5`, gate `4c68470` (N4)
- **FAIL / capital-max REFUTED (z=4)** — `d99f099`, gate `b2b156b` (N1, N5)
- **FAST-CERTIFIED-CONFIRMED** — `12e8fb5` (W6)
- **H-STIFF-VIOLATED** — `6a7c359` (N12)
- **JUMP-AT-EDGE-CONFIRMED** — `cd4cc04`, gate `053bda1` (W2)
- **JUMP-ELSEWHERE / window-excludes-2/π** — `a4dfd2c`→`5f53977` (N11)
- **L1-LEMMA-VERIFIED** — `821ed31` (W3)
- **MEMORY: CONFIRMED (Column A)** — `5f53977`, gate `20039d7` (W1)
- **MEMORY_CTRL = PARTIAL** — `9b9b6d9` (W7)
- **NULL (basin-credit-T)** — `cee3bff`→`60e3e1e` (N7)
- **NULL (edge-memory v1)** — `3795c19` (N10)
- **NULL-by-CHAOS (ω-vehicle)** — `9c3ed0f`→`6936df8` (N8)
- **REFUTED-with-redirect (bridge / holonomy=backprop)** — `702a26f` (N6)
- **ROUTING-FAILS** — `7560544`, prereg `ROUTING_EXPERIMENT_PREREG` (N2)
- **SUBSTRATE-NOT-READOUT** — `9b9b6d9` (N3)
- **2/π DECOMPOSED** — `ea78621` (W4)

*The frozen tokens for the IN-FLIGHT gates (z=4 constrained-ascent `a1c44e3`; resonance-routing
`a90d643`) are armed but not yet fired — they appear in Part 11, not here. This ledger records only
what has been decided.*

---

## 10.5 State of the ledger

**The recorded verdicts: twelve negative rows (N1–N12, eleven distinct frozen tokens — N5 is N1's
pre-committed active-set diagnostic on the same run), seven wins (W1–W7), and the two retractions
(EXP-96, EXP-103) that set the standard.** The negatives are not incidental to the wins — they are
load-bearing. The
capital-max form of z=4 is dead (N1); the fixed-K substrate does not route, confirmed from two
independent directions (N2, N3); EP underperforms BPTT on temporal credit (N4); the harmonic and
basin-credit rescues are null (N6–N9). Against that, the wins are narrow and hard: scale-free memory
does live in the critical phase (W1), the universal jump does sit at the lattice's own edge (W2), the
last import decomposes to a single geometric fact (W4), and the equilibrium gradient is exact (W5).

Nothing in this ledger is promoted. Every PROVEN-KERNEL row is gated by the blessed three; every
MEASURED row carries a frozen token and a commit; every HYPOTHESIS and IN-FLIGHT claim names the
measurement that would decide it. The seven-catch catalogue is the standing guard that keeps the
imports honest. **The ledger's credibility is not that the program was right — it is that when the
program was wrong, the record says so, at the same font size as when it was right.**
