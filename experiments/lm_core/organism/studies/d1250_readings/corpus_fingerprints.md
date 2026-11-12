# Resonance fingerprints of molecules and "reaction flows": what the corpus holds

Worker report, 2026-11-11. Read-only on all repositories. No dynamics or simulations were run. The only computations were
small Python checks on saved atlas files. Scripts and outputs are in
`/Users/parzival/workspace/foundation-runs/workers_2026-11-11/corpus_fingerprints/`. Literature not searched.

Corpus root below: `CL = /Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice`.
It is tracked in the parent `wayfaring` git repository, whose first coherence-lattice commit is 07ed69533 (2025-10-28).

## 0. Short answer

- **The work exists, and it is from November 2025, not 2024.** The question comes from Michael in a chat committed on
  2025-11-09 and written before 2025-11-02 (`CL/papers/chat_insights/skyrmion_chat.md:885`): "map the 'movement' of
  this intelligence through the periodic table and ... chemical reactions ... like atoms and their combinations follow
  the same mathematical movements of meaning through nested toroidal space." The measurements ran from 2025-11-07 to
  2025-11-24.
- **"Resonance fingerprint" here does not mean a molecule's spectrum.** It is the response of a 2D three-band
  Kuramoto-type lattice with fixed couplings θ★ (K=4.158, κ=0.109, β=0.130, σ=0.005). The lattice is driven by
  max-projections of an electron density. That density is mostly a promolecular Gaussian sum; real DFT was used for
  only a handful of systems. I found no IR, Raman, NMR or normal-mode spectra in the chemistry code. Grep across
  `CL/scripts` and the package found only unrelated hits.
- **Four "flow" findings were reported. None survives a check.**
  - (a) Reaction paths are "smooth paths on the coherence manifold" (Diels–Alder, SN2). PAS sat at the instrument's
    set-point. The same lattice retracted that set-point the next day.
  - (b) The "Winding Law": biosynthesis turns orthogonally in fingerprint space. My re-check reproduces the 72.7° angle
    from the saved file, but that angle is typical of unrelated molecules.
  - (c) The "reaction pendulum" Tryptamine→NMT→DMT (cos −0.95). It does not reproduce on the saved atlas.
  - (d) "Winding/toroidal trajectories of molecular reaction paths in fingerprint space." No code or data behind it.
- **No common statistic was ever computed for both language and chemistry with a shared null.** "Similar flows as
  language" is therefore an impression, not a measurement.

## 1. Timeline

| Date (git) | What | Where |
|---|---|---|
| 2025-10-28 | First coherence-lattice commit (language PAS work, `resonance-classifier.md`, `resonance-model.md`) | commit 07ed69533 |
| 2025-10-30/31 | Semantic kinematics of text: sentence embeddings (all-MiniLM-L6-v2), TSI by band, random-walk-on-sphere baseline | `CL/journal/2025-10-30-kinematics.md:39-43`; `CL/experiments/notebooks/semantic_kinematics.ipynb` |
| before 2025-11-02 | Michael asks the chemistry question; the assistant proposes OPTA, a "Resonance Atlas", and a "Pathway to Life river" | `CL/papers/chat_insights/skyrmion_chat.md:885, 903, 994-1015` |
| 2025-11-02 | Sketch papers b1 (orbital phase-topology atlas) and b2 (Coherence-Guided Chemistry: reactions as PLM rewiring) | commit 76248d079; now `CL/papers/current/resonance_atlas/b1-...md`, `CL/papers/sketches/b2-coherence-chemistry.md` |
| 2025-11-04 | b3 Resonance Atlas spec (H-Atlas-1/2/3) | `CL/papers/current/resonance_atlas/b3-resonance-atlas.md` (first in 1bebbb307) |
| 2025-11-07/09 | 7 molecule cubes, CGAT tuning, θ★ frozen; molecules settle to *fixed* spatial modes, no time loops | commit f295b77de; `CL/journal/2025-11-07-gemini-notes.md:157-177` |
| 2025-11-18 | Falsification Gauntlet G1-G3, including the Diels–Alder and SN2 "reaction path" tests | `CL/papers/current/resonance_atlas/gauntlett_falsification.md`; `CL/journal/2025-11-18-gauntlet-complete-summary.md` |
| 2025-11-19 | 0.76 retracted as a property of matter: white noise, pink noise and a sine wave also give 0.76 | `CL/journal/2025-11-19-the-carrier-wave-and-the-phantom.md:31-48` |
| 2025-11-20 | "Reaction Pendulum" (Tryptamine→NMT→DMT) and "Winding Law" (biosynthesis turns ~72-90°); Orthogonal Beam Search built on it | `CL/journal/2025-11-20-golden-physics-decoder-full-report.md:189-222`; `CL/journal/2025-11-20-physics-of-meaning.md:51-56, 94`; `CL/coherence_lattice/decoder/chem_generator.py:289-350` |
| 2025-11-24 | Codex journals generalise this to "winding in molecular reaction paths in fingerprint space", "toroidal" | `CL/journal/2025-11-24-eeg-temporal-manifold-q-transform.md:19, 42, 172, 231`; `...-zuco-c24-prototype-yag-nr.md:57`; `...-zuco-c24-multiscale-crs-yag-nr.md:75` |
| 2025-12-06 | "Theorem 20.1": reaction rate set by a coherence barrier | `CL/papers/opus_45/coherence_energy_matter.md:1256-1307` |
| 2026-02-11 | "Winding Law" re-defined on lattice simulations, not molecules | `CL/papers/current/lattice_theory/winding_law_empirical_closure.md`, `winding_law_formal.md` |
| 2026-03 | Synthesis paper: dates the program "Oct 2024 – Mar 2025"; reactions "PASSED" | `CL/papers/current/lattice_theory/resonance_atlas_universal_isomorphism.md:15-21, 45-56, 171-182` |
| 2026-03-25 | PLM torus note: "Chemical reactions show winding and orthogonality" | `CL/journal/theory/2026-03-25-plm-torus-unification.md:13-16, 97-103` |
| 2026-05-02 | Honest inventory of all chemistry (survey assistant) | `CL/papers/notes/2026-05-02-research-surveys/resonance_atlas_inventory.md` |
| 2026-07-06 | Outreach brief restates "universal attractor at PAS = 0.7656 across nearly a thousand organic molecules" | `wayfaring/GREEN_LOOM_OUTREACH_BRIEF.md:51` |

## 2. Inventory: documents and experiments

Status key:
- PROVED: a proof exists.
- MEASURED: data are present and the numbers trace.
- DERIVED: informal derivation.
- ASSERTED: stated without backing.
- WRONG: contradicted by data or physics.
- NOT FOUND: the backing could not be located.

| Path | Date | Claims | Backing (data / code present?) | Status |
|---|---|---|---|---|
| `CL/papers/chat_insights/skyrmion_chat.md:885-1015` | ≤2025-11-02 | The question; a plan for a "pathway to life" river of rising PAS/NPD | Chat only | ASSERTED (a plan) |
| `CL/papers/sketches/b2-coherence-chemistry.md:13-19, 55-67` | 2025-11-02 | Reactions are PLM rewirings; transition state (TS) = coherence instability (drift spike, TSI dip); pericyclic winding rule (H5) | No code | ASSERTED; testable hypotheses |
| `CL/papers/current/resonance_atlas/b1-orbirol-topology-map.md` | 2025-11-02 | Atlas organised by orbital phase topology | No code | ASSERTED |
| `CL/papers/current/resonance_atlas/b3-resonance-atlas.md:23, 102-114` | 2025-11-04, edited 2025-12-29 | H-Atlas-1 continents, H-Atlas-2 ladders, H-Atlas-3 pathway to life; CRS audit suite | Spec only. The audit suite was never run on chemistry (inventory line 185). | ASSERTED / untested |
| `CL/data/*.cube`, `CL/data/xyz/` (7 molecules + scrambled) | 2025-11-07 | Calibration set | Present | MEASURED (inputs) |
| `CL/out/theta_universal.json` | 2025-11-09 | Frozen θ★, calibrated 8/8 | Present (per inventory line 26) | MEASURED |
| `CL/out/atlas_v2.json` (N=139), `grand_atlas.json` (N=1000, ZINC, promolecular), `psychedelics_atlas.json` (N=58), `biopaths_atlas.json` (N=11) | 2025-11-19 to 2025-11-24 | Fingerprints | Present; I read them | MEASURED |
| `CL/papers/current/resonance_atlas/gauntlett_falsification.md:200-239` + `CL/scripts/reaction_test_organic.py` | 2025-11-18 | Diels–Alder, 11 DFT frames (B3LYP/STO-3G): PAS 0.76 at every frame, drift 0.029–0.041, legal=0 at every frame | Script present. Per-frame numbers exist only as a table in the doc; no saved output file. | MEASURED (doc table), but the geometry is wrong (§5) |
| `CL/scripts/reaction_test_sn2_real.py`; summary `CL/journal/2025-11-18-gauntlet-complete-summary.md:51-60` | 2025-11-18 | SN2 Cl⁻ + CH₃Br: "PAS remained high throughout" | Script present. **No per-frame numbers anywhere.** | NOT FOUND (numbers); the geometry has an inverted umbrella (§5) |
| `CL/scripts/reaction_test.py` | 2025-11-18 | Toy SN2 with Gaussian blobs, expects a TS dip | Prints `z_pas` under a "PAS" header (line 167); no output saved. The gauntlet doc (line 251) calls the toy result a "collapse" and blames the harness. | NOT FOUND (output) |
| `CL/journal/2025-11-19-the-carrier-wave-and-the-phantom.md` | 2025-11-19 | PAS 0.76 is the lattice's operating point; noise also reaches it; added an energy-density gate | Unit tests `CL/tests/test_universal_nulls.py` (per inventory lines 118-121) | MEASURED (retraction) |
| `CL/journal/2025-11-20-golden-physics-decoder-full-report.md:189-222` | 2025-11-20 | Tryptamine→NMT→DMT anti-aligned (−0.95); energies −5.33 / −5.09 / −5.37; Tyr→DOPA→DA 72.7°; "biosynthesis moves in 90° turns" | NMT run not saved. The saved psychedelics atlas (later, 2025-11-23) disagrees (§4). Tyr→DOPA→DA traces to `CL/scripts/analyze_chemical_paths.py` + `CL/out/biopaths_atlas.json`. | 72.7°: MEASURED and reproduced. "Winding Law": WRONG as a finding (null-typical). Pendulum: NOT REPRODUCED. |
| `CL/journal/2025-11-20-physics-of-meaning.md:51-56, 94` | 2025-11-20 | "Winding Law: evolution explores coherence space spirally ... linear interpolation (0°) is rare in biology"; Tryptamine→DMT "180° zig-zag" | A two-point step has no turn angle. The three-point version is above. | WRONG / ASSERTED |
| `CL/coherence_lattice/analytics/trajectory.py:26-80` | 2025-11-24 | Turn angle between consecutive difference vectors; classes LINEAR <30, ORTHOGONAL 70-110, ZIG-ZAG >150; meta-PAS | Code present. **No null model in the code or in any use I found.** | Code only |
| `CL/journal/2025-11-24-eeg-temporal-manifold-q-transform.md:19, 42, 172` (Codex) | 2025-11-24 | "Winding behaviour in molecular reaction paths in fingerprint space"; "molecular reaction sequences in V2 fingerprint space show winding trajectories consistent with ... a torus" | No script computes winding on reaction frames. No V2 fingerprints of reaction frames are saved. | NOT FOUND / ASSERTED |
| `CL/journal/2025-11-26-c27-universal-manifold-final-report.md:111-115, 155-167` | 2025-11-26 | Molecules land in meaningful regions of the text manifold | Molecules entered as **text prompts** containing the family name ("NAME. A FAMILY molecule. Tags: TAGS."), so family clustering is built in | MEASURED, but not about physics |
| `CL/journal/2025-11-20-shape-of-thought.md:13, 22-27` | 2025-11-20 | EEG "reaction pendulum": motion vs energy r = +0.018 over 23,270 states; "toroidal" PCA winding R² = 0.58 | EEG, not chemistry; r² ≈ 0.0003 | MEASURED, negligible effect |
| `CL/papers/opus_45/coherence_energy_matter.md:1256-1307` | 2025-12-06 | Theorem 20.1: k = A·exp(−ΔI‡/I_thermal); TS = maximum curvature / minimum coherence | Arrhenius re-labelled through a postulate E = ħω; no data. Its TS definition contradicts G3, where PAS was flat and drift did not peak at the TS. | DERIVED (relabel), unsupported |
| `CL/papers/current/lattice_theory/winding_law_empirical_closure.md:7-22, 54-73` | 2026-02-11 | "Winding Law" closed at "Type-2" level | Lattice simulations, not molecules. Defines "winding rate" = rate of orthogonal + zig-zag turns, which is not a winding number. | MEASURED (on a different object) |
| `CL/papers/current/lattice_theory/resonance_atlas_universal_isomorphism.md` | 2026-03 | Reactions "PASSED"; "the coherence fingerprint changes smoothly"; 0.76 "physically meaningful (s/p hybridization)"; program dated 2024 | The dates are wrong (git: 2025). No fingerprint beyond PAS/drift was recorded on reaction frames. The 0.76 sentence contradicts the 2025-11-19 retraction. | WRONG in parts |
| `CL/journal/theory/2026-03-25-plm-torus-unification.md:13-16, 97-103` | 2026-03-25 | "Chemical reactions show winding and orthogonality"; "a chemical reaction description traces a path on T^k" | The second sentence is about **text describing** reactions; no data cited for either | ASSERTED |
| `CL/papers/notes/2026-05-02-research-surveys/resonance_atlas_inventory.md` | 2026-05-02 | Honest survey: 0.76 is a set-point; the reaction tests are N=2 and the clamp explains them; the biopath ladder is flat; cross-modal results fail at scale | Verified numbers against files (its appendix) | MEASURED; agrees with me except where noted in §5 |
| `wayfaring/GREEN_LOOM_OUTREACH_BRIEF.md:51` | 2026-07-06 | "universal attractor at PAS = 0.7656 across nearly a thousand organic molecules"; "transition metals fail, exactly where the math predicts" | Contradicts the retraction. The gauntlet's own hypothesis (high Z) failed: bromine (Z=35) passes, iron (Z=26) fails. | WRONG |
| `wayfaring/06_intelligence/tzolkin_oscillator_network/docs/options/b3-resonance-atlas.md` | 2025-11-10 | Copy of the b3 spec (truncated before the CRS methods) | — | duplicate |

Also read and judged to be plans only: `CL/papers/notes/resonance_atlas.md`, `CL/experiments/notes/resonance_atlas.md`,
`CL/papers/sketches/a0-overview.md`, `CL/papers/current/resonance_atlas/b5-...`, `b6-...`, and the `notes/` folder.
`CL/papers/chat_insights/original_lattice_chat.md` (43k lines) has almost no chemistry; line 24260 is the only reaction
idea ("tracking PAS rise in reaction networks"). The protein-folding track (`CL/experiments/protein_folding/`, from
2026-02) is later and was not audited here.

## 3. What was concretely found about flows

| Strand | Exact content | Strength |
|---|---|---|
| Reaction paths (Diels–Alder) | PAS 0.76 at all 11 frames. Drift 0.029–0.041 with its maximum at t = −0.40 and minimum at t = +0.40; it does not sit at the labelled TS. Energies (rounded to 0.01 Ha) peak at t = −0.40 (−227.84), and the frame labelled "TS (Approx)" at t = 0 (−227.90) is *below* the reactants (−227.88). `gauntlett_falsification.md:220-231`. | **No flow signal.** PAS cannot move: the lattice clamps every input near 0.76. No fingerprint vector was saved per frame, so "the fingerprint changes smoothly" was never measured. |
| Reaction paths (SN2) | Only the sentence "PAS remained high (0.76) throughout" | NOT FOUND |
| Biosynthetic pathways ("Winding Law") | Two pathways: Trp→5-HTP→5-HT→NAS→Mel and Phe→Tyr→DOPA→DA→NE→Epi. One angle, Tyr→DOPA→DA = 72.7°, cited as "orthogonal winding". | Reproduces exactly, but is null-typical (§4). WRONG as a law. |
| "Reaction pendulum" Tryptamine→NMT→DMT | cos −0.95; NMT a high-"energy" intermediate | Original run not saved; the saved data disagree (§4) |
| Toroidal winding of reaction paths | Codex sentences on 2025-11-24, repeated on 2026-03-25 | No measurement exists |
| Pathway to life (H-Atlas-3) | Never run as specified. Adenine and the dipeptide are absent from `atlas_v2.json`. | On the four waypoints present, PAS is flat (§4) |
| Language side | Text trajectories of sentence embeddings show TSI above a random-walk-on-sphere baseline in fast bands (`2025-10-30-kinematics.md:39-43`). This is a small encoder's output, not the internal layers of a transformer; the GPT-2 internals came in 2026-03. | Not audited here. The cross-domain "same flows" claim has no shared statistic. |

## 4. My re-checks on saved files (MEASURED)

Scripts and outputs, all in `/Users/parzival/workspace/foundation-runs/workers_2026-11-11/corpus_fingerprints/`:

| Script | Output |
|---|---|
| `winding_recheck.py` | `winding_recheck.out` |
| `composition_baseline.py` | `composition_baseline.out` |
| `pendulum_check.py` | `pendulum_check.out` |
| `energy_size.py` | `energy_size.out` |
| `repeat_noise.py` | `repeat_noise.out` |
| `pathway_to_life.py` | `pathway_to_life.out` |

**4.1 The pathway vector.** I replicated `flatten_fingerprint_packet` from `CL/coherence_lattice/fingerprint.py:346-454`,
as used by `CL/scripts/analyze_chemical_paths.py`.
- On the biopaths atlas it gives 62 numbers per molecule. The three-view ("holographic") per-view features are *not*
  included, because the trigger key `pas_mean_v0` is absent. The pathway analysis therefore never used the features
  that carried the chirality result.
- 35 of the 62 features are constant across the 1000-molecule atlas.
- On the raw scale, four features carry 99% of the variance: `delta_E_loss` 0.61, `rho_mean` 0.22, `C_neg` 0.09,
  `C_pos` 0.08.

**4.2 Pathway turn angles, raw and z-scored** (z-scored on the 1000-molecule atlas):

| Pathway | Raw angles (°) | z angles (°) | Mean angle percentile among all reorderings (raw / z) | meta-PAS percentile (raw / z) |
|---|---|---|---|---|
| Serotonin, 5 molecules | 126.5, 107.3, 144.6 | 112.4, 142.9, 148.6 | 68 / 85 (of 120) | 70 / 47 |
| Catecholamine, 6 molecules | 120.6, **72.7**, 160.8, 101.3 | 93.9, 118.8, 124.5, 125.3 | 31 / 25 (of 720) | 64 / 99 |

- Each raw step is mostly one or two features. For example, Tyr→DOPA has 77% of its squared length in `delta_E_loss`,
  and NAS→Mel has 93% in `rho_mean`.

**4.3 Nulls.**
- Random triples of *unrelated* ZINC molecules, raw: median 130°; 20.6% fall in 70–110°, 28.6% above 150°, 2.1%
  below 30°.
- The same triples z-scored: median 121°; 28.3% in 70–110°.
- Theory, which my numbers confirm: three independent isotropic points turn at arccos(−1/2) = 120°, and a random walk
  turns at 90°.
- So "orthogonal turns" and "linear is rare" are what *any* sequence of distinct points shows. The biosynthetic order
  is not distinguished by its angles.

**4.4 Composition control.** The one hint is the catecholamine order's directedness in z-space (meta-PAS at the 99th
percentile). A trivial descriptor of six counts parsed from SMILES (C, N, O, S, ring closures, heavy atoms) gives the
97th percentile. The directedness is composition, not resonance physics. One pathway, two scalings and two statistics
were tested, so the hint is multiple-comparison-weak in any case.

**4.5 Pendulum.**
- On the saved psychedelics atlas, the raw Tryptamine→NMT→DMT angle is 0°. One feature dominates it: `R_ratio` is
  above 10⁴ in 53 of 58 molecules (6.2×10⁸ for DMT, against 0 for tryptamine), a numerical blow-up.
- Dropping `R_ratio` and z-scoring gives 72.8°, not the reported cos −0.95 (about 162°). The chance that a random
  psychedelic triple turns by at least 72.8° is 0.89.
- Saved energy densities: Tryptamine −4.904, NMT −4.841, DMT −5.357. The journal reported −5.33, −5.09, −5.37.
  NMT is still highest, but tryptamine moved by 0.43.

**4.6 How stable is the "energy"?**
- The same amino acids in two atlases differ in `energy_density` by 0.05–0.23 (Tyr −5.276 vs −5.404; Trp −5.213 vs
  −5.439; Phe −5.306 vs −5.355).
- The population standard deviation is 0.135 (N=1000). Many pathway "uphill/downhill" steps are this size or smaller.
- Across the 1000 molecules, `energy_density` hardly tracks size (Spearman with heavy-atom count −0.05), so it is not
  a size proxy. Its run-to-run noise floor was never measured.

**4.7 Pathway to life.** PAS for water, methane, ammonia and glycine is 0.7649, 0.7646, 0.7633 and 0.7650. That is flat
within 0.0017, against an atlas spread of 0.0026. No ladder.

## 5. Errors and contradictions found (beyond the 2026-05-02 inventory)

1. **The "Diels–Alder" system is not butadiene + ethene.** `CL/scripts/reaction_test_organic.py:26-53` places 4 H on
   butadiene (C₄H₆ needs 6) and 2 H on ethene (C₂H₄ needs 4). The system is C₆H₆, and the "product" is not
   cyclohexene (C₆H₁₀). The geometry is a hand-scripted approach, not an IRC or NEB path.
2. **The SN2 umbrella is inverted.** `CL/scripts/reaction_test_sn2_real.py:29-62` puts the methyl hydrogens at
   x = +0.4 when Br is bonded at +x (t = −1), and at x = −0.4 when Cl is bonded at −x (t = +1). In real CH₃X the
   hydrogens lean away from the bonded halogen.
3. **The labelled TS is not the energy maximum** (Diels–Alder table, §3). The inventory (line 101) calls the profile
   "a normal saddle". The gauntlet (doc line 241) says "the expected barrier". The maximum sits at t = −0.40, not at
   the frame labelled TS.
4. **The goalposts moved.** G3's written hypothesis was coherence loss at the TS
   (`gauntlet-complete-summary.md:52`), and b2's H1 predicted a drift spike at the TS. Neither appeared, and the null
   was re-labelled "PASS (Surprising Stability)".
5. **The 2025-11-24 Codex journals turn one biosynthesis angle into "winding in molecular reaction paths ...
   torus-like".** Biosynthetic steps join different molecules made by enzymes; they are not reaction coordinates.
   No torus chart, winding number or TDA was ever computed on molecular sequences.
6. **The March 2026 synthesis** dates the work 2024 (`resonance_atlas_universal_isomorphism.md:45-56`). It says the
   alignment "was demonstrated across 999 molecules", while its own table shows 0.088 on the grand atlas, and the
   inventory reports chance-level retrieval. It describes the atlas as encoded "using the same Coherence Learning Rule".
   The reaction scripts run fixed θ★ couplings (`reaction_test.py:102-113`), so that sentence does not describe these
   runs.
7. **Self-contradiction on Tryptamine→DMT.** `physics-of-meaning.md:55` calls it "180° Zig-Zag", while
   `protocol-c6-winding-thought.md:98` calls the same path "Orthogonal/Spiral".
8. **The outreach brief** (`GREEN_LOOM_OUTREACH_BRIEF.md:51`) presents the retracted 0.7656 as a universal attractor
   of organic matter.

## 6. How strong is the flow finding?

Taken as evidence that reactions or biosynthesis "move in certain flows through fingerprint space", the corpus has
essentially nothing that survives:
- PAS cannot register flow, because the instrument clamps it.
- The one reproducible pathway number (72.7°) is typical of unrelated molecules.
- The pendulum does not reproduce on the saved data.
- The toroidal-winding sentences have no data behind them.
- What remains real and reproducible is narrow: the chirality test (N = 1 pair) and the iron failure. Neither is
  about flow.

There is also a physics point (DERIVED, standard): equilibrium chemistry has no net probability currents
(microscopic reversibility). A single IRC is a gradient path in mass-weighted coordinates, so it cannot loop. Any
"winding" of a single reaction path seen through a nonlinear fingerprint map is a projection effect. A real flow,
meaning a net circulation, needs a drive. That is exactly the program's current reading of life ("drive + handed
current"), and it also predicts that undriven chemistry should *not* show the flows Michael remembers.

## 7. A clean modern re-test (no organism compute; preregister before numbers)

- **Question.** Do trajectories in chemistry and in language show the same *time-ordered* structure, beyond
  path-matched nulls?
- **Data.**
  - (i) Real reaction paths with DFT energies along NEB/IRC: Transition1x and Grambow-type sets (named from memory;
    literature not searched). Include forward and reversed paths.
  - (ii) Equilibrium MD of a few small molecules.
  - (iii) A *driven* chemical network: a Markov jump model of an enzyme cycle with a chemical-potential drive Δμ,
    swept from 0 upward.
  - (iv) Per-token hidden states of a small open transformer on natural text, plus word-shuffled and reversed text.
- **Representations.**
  - (a) A standard chemistry descriptor (e.g. SOAP or Coulomb-matrix eigenvalues).
  - (b) Trivial composition and distance histograms as a baseline.
  - (c) Optionally the old lattice fingerprint, z-scored with `R_ratio` repaired, to see whether it adds anything over
    (a) and (b).
- **Statistics, the same on every substrate.**
  1. Turn-angle distribution against surrogates that keep the step-length sequence (phase-randomised steps) and
     against the 120° i.i.d. / 90° random-walk references.
  2. Time asymmetry: forward-vs-reversed Lévy area, and net cycle currents on a coarse-graining into cells of the top
     principal components. This is the "time-ordered reading" of `StationaryCirculation.lean`.
  3. Winding numbers only if a circular coordinate is first found, e.g. by persistent cohomology, with a shuffle null.
- **Predictions to commit beforehand.**
  - Equilibrium MD: zero currents within error.
  - NEB/IRC: curvature concentrated near the saddle; no loops.
  - Driven network: currents that grow with Δμ, with entropy production equal to current × affinity.
  - Text: a nonzero arrow (forward ≠ reversed); shuffled text loses it.
- **What "similar flows" means.** Chemistry and language may be called similar only if both beat their nulls on the
  same statistic in the same direction.

## 8. Ranked leads for the current program

Frame: the lead's three lines (ascent, ledger, loop closure) and Michael's "life is a flowing ... chirality so
equilibrium just misses".

1. **Retire the old flow claims in writing; cheap and needed before any paper pass.**
   - The "Winding Law" (biosynthesis) is null-typical.
   - The "reaction pendulum" is not reproducible.
   - "Reaction paths wind on a torus" has no data.
   - The 0.7656 "attractor" is the instrument's set-point.
   - The 2024 dates are wrong.
   - The program's honesty gradient benefits, and the paper pass will meet these sentences in the outreach brief and
     the March synthesis.
2. **Ledger line, concretely chemical: driven cycle currents.**
   - The finite Markov model of a chemical cycle under drive Δμ is exactly the setting of `StationaryCirculation.lean`
     and `NonreciprocalFlow.lean` (foundation worktree `Foundation/Rung0_Substrate/`).
   - A short preregistered entry would show that circulation vanishes at Δμ = 0, grows with the drive, and is paid for
     at the rate the Lean ledger states.
   - This gives Michael's "flow" a real, checkable form in matter: flow = current under drive. It sits next to the
     self-writing ring.
3. **Loop-closure line: autocatalysis as "a write the current feeds".**
   - The self-writing ring's open item is a write fed by the current (life-law note, DESIGN 11.238-11.240).
   - Its chemical analogue is a cycle whose flux raises its own rate constant (autocatalysis).
   - A toy test: does stored order raise captured work? It is the same mathematics and would give the loop line an
     instance in chemistry.
   - Not started anywhere in the corpus.
4. **The cross-substrate flow test (§7), language against chemistry.**
   - Medium cost, CPU only.
   - Expected answer: language has an arrow and equilibrium chemistry does not. That would confirm "flows need a
     drive" rather than "chemistry flows like language".
5. **The organism's own fingerprint trajectory during continuous operation.**
   - Read the Lean-backed mode fingerprint (`ModeMap.lean`, `MassWeightedModeMap.lean`: Lipschitz, phase-shift and
     permutation invariance) over time, and test for net circulation with the same time-ordered statistic.
   - This measures Michael's "self as a chiral circulating loop" directly.
   - Expect zero while the rhythm is gated off during learning.
6. **Lowest: rebuild the resonance atlas.** Not recommended now.
   - The instrument clamps to its set-point.
   - It fails on the d-block.
   - It runs mostly on promolecular densities.
   - Text↔matter alignment falls to chance at N≈1000.

## 9. Not found

- Per-frame SN2 DFT numbers.
- Any saved fingerprint vectors for reaction frames.
- The original NMT run behind cos −0.95.
- Any code or data behind "winding/toroidal reaction paths in fingerprint space".
- Any test of H-Atlas-3 with adenine or a dipeptide.
- Any run of the CRS audit suite on chemistry.
- Any chemistry work before 2025-10-28 in git. If earlier work exists outside these repositories (another machine, a
  chat export), I did not find it.
