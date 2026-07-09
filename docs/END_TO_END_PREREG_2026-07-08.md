# END-TO-END TRANSDUCTION — PREREGISTRATION

*Rig: `experiments/ep_kuramoto/end_to_end.py` (OWN NEW file). This doc is the frozen pre-registration the
verdict answers to; it is pinned BEFORE any scoring run and the rig REFUSES the verdict unless this file is
git-committed clean (`--confirm-verdict` + `prereg_committed()`, the `mouth_lattice.py:865-881` /
`w2_intervention.py:531-547` idiom). 2026-07-08 · EP-Kuramoto track. NO lake, NO engine, NO git write from
the rig; `foundation/` is a NESTED repo — no `git add` from the parent, the orchestrator commits. I own the
rig + this prereg; `w2_intervention.py`, `mouth_lattice.py`, `drive_maps.py` are READ-ONLY (a live agent
may hold them) — the rig REPRODUCES their machinery self-contained with `file:line` citations rather than
importing, exactly as `w2_intervention.py` reproduced `rolling_ep.py`'s substrate. Every `file:line` below
was opened this session before being cited (INTEGRITY SCAR).*

**Tiers (never rounded up).** `MEASURED` [frozen token + sha] · `CARRIED` [imported/published] ·
`DERIVED` [algebra shown] · `PROVEN-KERNEL` [Lean, blessed-three, no `sorry`] · `HYPOTHESIS` [what this rig
tests] · `REFUTED`.

**Standing errata inherited (`docs/ERRATA_2026-07-09.md`, `c827103`).** W3 is RESOLVED-BY-CONCESSION and
SCOPED-TO-TOY, not "closed"; W2 is a GATING wall, **not** "the only wall"; the cancellation lemma
reproduces ROUTING-FAILS and is SILENT on the nine; "δ is outside EP" is REFUTED (a Hermitian δ survives —
`DELTA_QUESTION_2026-07-08.md`). None of these are re-used as settled here.

---

## 0. The question — the bar W2-STANDS did not measure

`W2-STANDS` (frozen, `4412682`, `experiments/ep_kuramoto/w2_intervention.py` + `out_w2_intervention.log`)
scored the **unsupervised clusterability** of the settled L1 state: its PRIMARY ruler is held-out
spectral-clustering RECOVERY of the concept partition (`w2_intervention.py:33-40`), and it found
adj-recovery `0.053` (M-1) vs DG anchor `0.026`, margin `0.15` UNMET ⇒ `recov_lift_ok=False`
(`out_w2_intervention.log:51`). But its own CORROBORATING supervised probe — a ridge decoder FIT on
TRAIN-synonym settled features, SCORED on HELD-OUT synonyms — read `0.575` vs chance `0.125`,
`sup_lift_ok=TRUE` (`out_w2_intervention.log:52,46`). The token's own note: *"a trained probe reads the
settled readout (a W3-decodability effect) but the settle DESTROYS the unsupervised-clusterable GEOMETRY —
the SEPARATION (W2) wall stands EVEN THOUGH THE INFO IS LINEARLY PRESENT"* (`w2_intervention.py:519-524`).

**The architecture does not end in an unsupervised clustering. It ends in a TRAINED mouth**
(`READOUT-LEARNED-LINEAR-CEILING`, `78863ea`: there is NO physically-forced readout — the mouth must be
LEARNED; `MOUTH-AS-LATTICE`: the learned-linear readout IS an EP-trained output-oscillator layer,
isomorphism exact to `2.22e-15`, `mouth_lattice.py:26-33`). So the honest end-to-end test scores the FULL
pipeline on the bar the architecture actually presents:

> **Q. Does the full architecture work — EAR → SETTLE → EP-TRAINED LATTICE MOUTH → HELD-OUT concept decode?**
> Not "is the settled state unsupervised-clusterable" (W2-STANDS, a bar the architecture need not clear),
> but "does a mouth trained by the substrate's own learning law (`finiteTempEP`), reading the settled
> state, decode a HELD-OUT synonym's concept — and does the SETTLE contribute, or is the substrate a
> passive kernel the mouth reads through?"

This is a **both-way** test with a control **designed to kill the reframe**.

---

## 1. The architecture and the five arms

One clamped-relaxation substrate (faithful to `w2_intervention.py:120-161`, itself faithful to
`rolling_ep.py:169-236`): content sites `C`, distractor `D`, readout `R`, hidden `H`; clamp set `S=C∪D`
(Dirichlet drive), free set `F=R∪H` descends the restricted XY energy by gradient flow
(`BindingRelaxation.lean:90` `restrictedEnergy_hasGradientAt`; `:148` the binding atom). Ferromagnetic
ordered/stiff operating point `g_op=3.0` (the regime where separation lives — `W2_DIAGNOSIS_2026-07-08.md`
§3, `BINDING_VS_SEPARATION_2026-07-08.md`).

**THE EAR** = the M-1 similarity-preserving map (`w2_intervention.py:214` `m1`: `wrap(gain·(P@m))`, a
fixed dense metric-preserving projection `P` of the concept meaning `m` onto the content-site target
phases). Content sites are HARD-clamped at those phases — the **strong-field (Dirichlet) limit of the
EP-clean Zeeman phase-clamp ear** (`Foundation/Rung0_Substrate/Zeeman.lean:2` "the EP-clean ear that
resolves THE FORK": form-2 per-site potential `−hₖcos(θₖ−φₖ)`, `zeeman_ear_mag_hasDerivAt`/
`zeeman_ear_phase_hasDerivAt`, BOTH `h` and `φ` EP-clean, `Zeeman.lean:32-38`; for a one-hot input the
off-diagonal coupling ear reduces to this per-site phase pin, `THE_EAR_2026-07-08.md:254-260`). M-1
imports its cross-synonym similarity from the metric-preserving `h` (Johnson–Lindenstrauss;
`THE_EAR:311-322` MEASURED). This is the meaning-PRESERVING ear.

**THE MOUTH** = an EP-trained output-oscillator layer (`mouth_lattice.py:235-371`, reproduced): couplings
`(wᶜ,wˢ,b)` trained by the `finiteTempEP` two-phase contrast `∂_c⟨L⟩ = β·Cov(L, ∂_c u)`
(`FiniteTempEP.lean:206`, general `ι`/`u`; instantiated at ι = the C output-token microstates), decode =
`argmax_a Re z_a` (`mouth_lattice.py:210-212`). Trained on TRAIN-synonym features, scored on HELD-OUT
synonyms. This is the `READOUT-LEARNED-LINEAR-CEILING` bar, native.

| # | arm | ear | settle? | mouth reads | role |
|---|---|---|---|---|---|
| a | **`m1_settled`** | M-1 | YES | settled readout `θ*[R]` | **END-TO-END (PRIMARY)** — the full pipeline |
| b | **`m1_no_settle`** | M-1 | **NO** | raw drive `clamp[C]` | **DECISIVE CONTROL** — same mouth, raw input |
| c | **`golden_settled`** | golden hash | YES | settled readout | **DG-FAILS ANCHOR** — meaning-blind ear (must ≈ chance) |
| d | **`scramble_settled`** | M-1 proj ∘ private | YES | settled readout | **SCRAMBLE CONTROL** — same DOF, similarity destroyed |
| e | *(unsupervised ruler)* | — | — | settled readout | **W2-STANDS quantity** — `eigvec_recovery` on arm (a), reported alongside |

Diagnostic sixth arm `golden_no_settle` (golden ear, raw drive) is scored too: it confirms the raw-drive
lift is a SIMILARITY effect (M-1) and not a capacity/leak effect (golden synonyms get uncorrelated codes ⇒
raw-drive golden ≈ chance; `W2_DIAGNOSIS §3` MEASURED golden held-out `0.118≈chance`).

**The decisive control, stated sharply.** Arm (b) is the SAME EP-trained mouth architecture (identical
DOF), reading the M-1 drive DIRECTLY with no settle — "what a trained probe achieves where the info
provably lives" (`READOUT_LEDGER:158`, the `d'≈10.85` drive ceiling; `w2_intervention.py:29,451`
`m1_drive` measured held-out decode `0.986`). **If the raw drive decodes ≥ the settled state, the settle
CONTRIBUTED NOTHING** — the substrate is a passive kernel and the mouth does all the work. This control
must be able to KILL the reframe.

---

## 2. Rulers (scale-robust only) + matched capacity

**PRIMARY ruler = EP-trained-mouth HELD-OUT concept decode accuracy.** Mouth couplings EP-trained
(`finiteTempEP` closed form, `mouth_lattice.py:263-277,356-371`) on standardized TRAIN-synonym `[cosθ,sinθ]`
features; decode `argmax_a Re z_a` on the disjoint HELD-OUT synonyms (`w2_intervention.py:358-367`
`split_syn`, verbatim). Chance = `1/C`. This is a supervised trained bar — the architecture's actual
output — NOT the unsupervised clusterability W2-STANDS scored.

**REPORTED ALONGSIDE = the W2-STANDS unsupervised quantity.** `eigvec_recovery_acc` — NJW spectral
clustering recovery of the concept partition on held-out settled features, CHANCE-CORRECTED so
`chance_adj=0` at every scale (`w2_intervention.py:312-355`, reproduced verbatim — the raw-Hungarian
`+0.167` up-bias is subtracted per-call; NO raw-recovery). Both bars visible in one run: the trained bar
(decode) and the unsupervised bar (recovery). NO cos-magnitude, NO eigengap, NO raw-recovery ruler is used
(the five scale-sensitivity bites: PPL-blindness, eigengap-closure, cos-overlap dilution, the n=8
below-chance artifact, the raw-Hungarian up-bias).

**MATCHED CAPACITY — asserted numerically.** `N_C = N_R` is asserted at config time, so the settled
feature (`2·N_R`, readout sites) and the raw-drive feature (`2·N_C`, content sites) have IDENTICAL
dimension; every arm's mouth carries `mouth_dof = (2·N_R+1)·C` fitted DOF (`mouth_lattice.py:220-222`),
asserted EQUAL across all arms in-code (a settle arm beating a SMALLER mouth would be unfair, and vice
versa). The scramble control routes through the SAME projection `P` as M-1 (identical params), swapping
only the meaning for a per-token private vector (`w2_intervention.py:200-214`), isolating the
similarity-preservation MECHANISM from the dense-code CAPACITY.

---

## 3. Anti-PPL metric pre-cert — TWO-SIDED, HARD-GATED FIRST, AT VERDICT SCALE

The guard the program earned after FIVE metric bites. Run FIRST, ALWAYS at verdict scale (`C=8`),
independent of `--smoke`; a FAIL ABORTS to VOID before any arm is scored. `precert_end_to_end(C=8, …)`
certifies BOTH rulers two-sidedly AND the mouth's EP gradient:

- **DETECT** (planted concept signal that GENERALIZES across held-out synonyms — shared per-concept ring
  mean + synonym jitter + context noise): EP-mouth held-out decode `≥ chance + PRECERT_DECODE_MARGIN` AND
  `eigvec_recovery ≥ PRECERT_RECOV_ADJ`.
- **REJECT** (planted null — per-token PRIVATE ring means, no cross-synonym structure ⇒ held-out
  generalization impossible): EP-mouth held-out decode within `MARGIN_CHANCE` of chance AND
  `eigvec_recovery < PRECERT_NULL_RECOV_ADJ`.
- **EP-GRADCHECK** (the mouth trains by the finiteTempEP gradient, both-way): planted separable loss ⇒
  closed-form EP grad == central finite-difference of ⟨L⟩ (residual `≤ GRAD_TOL`); CONSTANT per-token loss
  ⇒ EP grad `== 0` exactly (`≤1e-12`, no phantom gradient) (`mouth_lattice.py:328-353`, reproduced).

**Determinism.** `numpy.default_rng` + `scipy.kmeans2`/`linear_sum_assignment` with fixed integer seeds
ONLY; NO raw `hash()`. Re-running a seed is bit-identical.

---

## 4. FROZEN both-way tokens + pinned margins (declared BEFORE any scoring)

Pinned constants (mirrored as module constants in the rig; never rounded up mid-run):

| constant | value | meaning |
|---|---|---|
| `LIFT_MARGIN` | `0.15` | settled decode must exceed BOTH the golden anchor AND chance by ≥ this (the DG-FAILS bar) |
| `CTRL_MARGIN` | `0.10` | settled decode must exceed the scramble control by ≥ this (mechanism, not capacity) |
| `SETTLE_MARGIN` | `0.05` | settled must exceed the no-settle raw-drive by ≥ this to say **the settle CONTRIBUTES** |
| `CEILING_MARGIN` | `0.30` | the raw-drive (no-settle M-1) must exceed chance by ≥ this, else the bench is broken → VOID |
| `PRECERT_DECODE_MARGIN` | `0.45` | pre-cert planted mouth decode ≥ chance + this |
| `PRECERT_RECOV_ADJ` | `0.25` | pre-cert planted adj-recovery ≥ this |
| `PRECERT_NULL_RECOV_ADJ` | `0.10` | pre-cert null adj-recovery < this |
| `MARGIN_CHANCE` | `0.10` | pre-cert null decode within this of chance |
| `GRAD_TOL` | `2e-7` | EP closed-form grad vs FD-of-loss |

Let `s` = `m1_settled` decode, `ns` = `m1_no_settle` decode, `g` = `golden_settled` decode, `scr` =
`scramble_settled` decode, `chance = 1/C`. Define:

```
beats_golden         = (s ≥ g + LIFT_MARGIN) and (s ≥ chance + LIFT_MARGIN)
beats_scramble       = (s ≥ scr + CTRL_MARGIN)
pipeline_beats_floor = beats_golden and beats_scramble
settle_contributes   = (s ≥ ns + SETTLE_MARGIN)
ceiling_ok           = (ns ≥ chance + CEILING_MARGIN)     # the raw drive carries the info -> bench valid
```

| Token | Fires when | Meaning |
|---|---|---|
| **`PIPELINE-WORKS`** | `ceiling_ok` ∧ `pipeline_beats_floor` ∧ `settle_contributes` | end-to-end held-out decode beats golden AND scramble AND beats the no-settle control by `SETTLE_MARGIN` ⇒ **the substrate CONTRIBUTES and the architecture functions**; W2-STANDS was measured on a bar the architecture need not clear. |
| **`PIPELINE-WORKS-BUT-SETTLE-IS-INERT`** | `ceiling_ok` ∧ `pipeline_beats_floor` ∧ ¬`settle_contributes` | beats golden + scramble but TIES/LOSES to the no-settle raw drive ⇒ **the substrate is a passive kernel, the mouth does all the work** — a DEVASTATING honest finding for the whole program. |
| **`PIPELINE-FAILS`** | `ceiling_ok` ∧ ¬`pipeline_beats_floor` | no held-out lift over the golden/scramble floor ⇒ **W2 is a real wall for the trained bar too** (the settle+mouth cannot recover concept identity even though the drive carries it). |
| **`VOID`** | ¬pre-cert ∨ ¬`ceiling_ok` | rulers uncertified, or the raw drive itself cannot decode (bench broken / control invalid) — no adjudication earned. |

**The token the author most needs to be able to lose to is `PIPELINE-WORKS-BUT-SETTLE-IS-INERT`, and it is
made genuinely reachable by construction**: the no-settle arm reads the pristine M-1 drive (`m1_drive`
measured held-out decode `0.986`, `w2_intervention.py`) while the settled arm reads the same signal after
the substrate's `~18×` contraction (`G_emp≈0.05`, `W2_DIAGNOSIS §4` MEASURED, which drove the settled
decode down to `0.575`). If that contraction gap survives the trained mouth — the standing evidence
predicts it will — `settle_contributes=False` fires the INERT token cleanly. `PIPELINE-WORKS` demands the
settle make concept identity MORE decodable than the raw input, a strong and falsifiable bar; the rig does
NOT prejudge it.

**Both-way self-test.** The adjudicator is fired on planted surfaces in the smoke: a surface with
`s>ns>g` fires `PIPELINE-WORKS`; `s≈g` (or `s<ns`) with the same ceiling fires INERT/FAILS; a broken
ceiling fires VOID — each token demonstrated reachable before the real numbers land.

---

## 5. Predicted outcomes (HYPOTHESIS — the rig is NOT fired here) and honest non-claims

**Prediction (not a verdict).** The standing frozen evidence — `m1_drive` held-out decode `0.986` vs `m1`
settled decode `0.575` on the very substrate this rig uses (`w2_intervention.py`, `out_w2_intervention.log`)
— predicts the raw-drive no-settle arm will BEAT the settled arm, i.e. **`PIPELINE-WORKS-BUT-SETTLE-IS-
INERT`** is the likely token, with the settled arm still clearing the golden/scramble floor (settled `0.575`
≫ chance `0.125`). But the EP mouth is a different scorer than the ridge probe, and this rig is what
converts the prediction into a MEASURED both-way token; it is not prejudged.

**Honest non-claims.** (1) No scoring verdict is fired by this agent — smoke + gate only; the verdict is a
separate GATED launch. (2) The ear is M-1 (a FROZEN metric-preserving projection, similarity IMPORTED from
a pre-semantic `h`, not a LEARNED ear — `THE_EAR §5.1` MEASURED); a learned ear preserving SEMANTIC
similarity is a different, open question (`GROWN-ENCODER` `MEMORIZES-NOT-GENERALIZES`). This rig tests
whether the pipeline works GIVEN a similarity-preserving ear, not whether such an ear can be learned. (3)
The mouth-EP coverage is a legal application of the blessed `Mouth.lean:92`/`FiniteTempEP.lean:206` nodes,
reproduced in numpy; the numpy reproduction is `MEASURED` (gradcheck), not itself kernel. (4) An INERT
verdict indicts THIS substrate/operating-point/ear combination on THIS decode task — it does not by itself
refute every possible substrate contribution; but it does show the settle adds nothing the trained mouth
could not read off the input, which is the load-bearing claim. (5) Keystones untouched: `z=4`, `K_BKT`,
`R₀(2/π)=0.30320246` appear in no adjudication above (anti-circularity).

---

## 6. Provenance (every `file:line` opened this session)

| Claim | Tier | Source |
|---|---|---|
| W2-STANDS PRIMARY = unsupervised held-out recovery; adj-recov 0.053 vs 0.026, margin unmet | MEASURED | `w2_intervention.py:33-40`; `out_w2_intervention.log:35,51` |
| W2-STANDS supervised probe (fit-train/score-heldout synonyms) decode 0.575 > chance | MEASURED | `w2_intervention.py:265-271`; `out_w2_intervention.log:46,52` |
| the settle DESTROYS unsupervised geometry though info is linearly present | MEASURED (token note) | `w2_intervention.py:519-524` |
| M-1 drive ceiling held-out decode 0.986 (raw-drive = where the info lives) | MEASURED | `w2_intervention.py:29,451`; `out_w2_intervention.log:39` |
| substrate = clamped restricted-XY relaxation, ordered/stiff `g_op` | CARRIED | `w2_intervention.py:120-161`; `BindingRelaxation.lean:90,148` |
| M-1 similarity-preserving map = the meaning-preserving ear | MEASURED | `w2_intervention.py:200-214`; `THE_EAR_2026-07-08.md:311-322` |
| M-1/Dirichlet content-clamp = strong-field limit of the EP-clean Zeeman phase-clamp ear | DERIVED + PROVEN-KERNEL (scope) | `Zeeman.lean:2,32-38`; `THE_EAR:254-260` |
| mouth = EP-trained output-oscillator layer; decode `argmax Re z_a`; DOF `(2N_R+1)·C` | DERIVED + PROVEN-KERNEL (nodes) | `mouth_lattice.py:26-33,210-222,235-371`; `FiniteTempEP.lean:206`; `Mouth.lean:92` |
| READOUT-LEARNED-LINEAR-CEILING (no forced readout; mouth must be learned) | MEASURED | `78863ea`; `mouth_lattice.py:9-10,18-24` |
| ~18× settle contraction `G_emp≈0.05` all operating points | MEASURED | `W2_DIAGNOSIS_2026-07-08.md §4` |
| eigvec-recovery chance-corrected (no raw-Hungarian up-bias); scale-robust | CARRIED | `w2_intervention.py:312-355` |
| disjoint train/test synonym split (held-out generalization) | CARRIED | `w2_intervention.py:358-367` |
| gate idiom (`--confirm-verdict` + prereg-committed-clean) | CARRIED | `mouth_lattice.py:865-881`; `w2_intervention.py:531-547` |

*One sentence: the rig runs the full EAR → SETTLE → EP-TRAINED-MOUTH pipeline and scores held-out concept
decode against the golden/scramble floor AND against the decisive no-settle raw-drive control — freezing
`PIPELINE-WORKS` only if the settle makes concept identity MORE decodable than the input, and making the
devastating `PIPELINE-WORKS-BUT-SETTLE-IS-INERT` easy to fire, because the standing evidence says the
substrate's contraction leaves the trained mouth reading better off the raw drive than off the settled
state.*
