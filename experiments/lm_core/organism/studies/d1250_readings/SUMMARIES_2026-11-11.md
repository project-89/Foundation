# corpus:fingerprints

/Users/parzival/workspace/foundation-runs/workers_2026-11-11/corpus_fingerprints.md

None of the four reported "flow" findings for molecules holds up. The scripts and outputs from my checks are in `/Users/parzival/workspace/foundation-runs/workers_2026-11-11/corpus_fingerprints/`.

1. **What the work is (MEASURED).** It dates from Nov 2025, not 2024 as the March 2026 synthesis says. The question is Michael's own (`papers/chat_insights/skyrmion_chat.md:885`). The "fingerprint" is the response of a Kuramoto-type lattice with fixed couplings, driven by electron densities. It is not a molecular spectrum.

2. **Reaction paths (Diels–Alder, SN2).**
   - PAS stays at 0.76 because the lattice holds every input there, noise included; the corpus itself retracted 0.76 as a property of matter on 2025-11-19.
   - The Diels–Alder geometry lacks hydrogens: it is C₆H₆, not butadiene + ethene.
   - The SN2 hydrogen umbrella points the wrong way.
   - The frame labelled "transition state" is not the energy peak.
   - No per-frame SN2 numbers exist.
   - Status: no flow signal; partly WRONG.

3. **"Winding Law": biosynthesis turns at about 90° (WRONG as a finding).**
   - The quoted 72.7° (tyrosine → L-DOPA → dopamine) reproduces exactly from the saved file.
   - But triples of unrelated molecules have a median turn of 130°, with 21% falling between 70° and 110°.
   - The true pathway order is not special among reorderings.
   - Where the order does look directed, a trivial atom-count descriptor matches it.

4. **"Reaction pendulum" (tryptamine → NMT → DMT, cos −0.95): NOT REPRODUCED.**
   - On the saved atlas the raw angle is 0°, because one feature (`R_ratio`) blows up numerically.
   - With that feature removed, the angle is 72.8°, which is also typical of random triples.
   - The reported energy values differ from the saved ones.

5. **"Toroidal winding of reaction paths in fingerprint space" (NOT FOUND / ASSERTED).** No code or data computes it. Language and chemistry were never compared on a shared statistic with a shared null. The outreach brief still presents the retracted 0.7656 as a universal attractor of organic matter.

6. **Lead.** Equilibrium chemistry has no net currents, so real flow needs a drive (DERIVED, standard physics). The report ranks:
   - driven chemical cycle currents, as the "ledger" line, using the existing StationaryCirculation and NonreciprocalFlow Lean files;
   - autocatalysis, as the "loop closure" line;
   - a preregistered cross-substrate test of time asymmetry, language against chemistry.

Literature not searched.

# corpus:transformers

Report: /Users/parzival/workspace/foundation-runs/workers_2026-11-11/corpus_transformers.md
My check scripts: /Users/parzival/workspace/foundation-runs/workers_2026-11-11/corpus_transformers/ (no model or organism was run)

1. **ASSERTED / DERIVED — the "fiber bundle" is a naming, not a measured bundle.** Its "base" (exp(H2)) and "total space" (exp(H1)) are two entropy orders of one spectrum, so their ratio is at least 1 for any spectrum. The ratio is not universal: Qwen3-8B per layer runs from 1.66× to 5.54×, and random matrices give 1.3–1.5×. The "safe dimension" theorem is marked "TODO: Proof". The corpus's own best paper calls the full bundle reading a picture, with only RoPE exact.

2. **PROVED — the structural part.** Lean LMHYP-0022/0023/0024 shows that the attention write is a directed Lohe coupling and that residual addition plus normalization is a retraction-Euler step. The depth limit holds only under supplied premises.

3. **WRONG — "language moves on a torus", as tested.**
   - The torus and winding reading was falsified: SmolLM2 residual paths are contractible loops.
   - The early low dimension (1.6–7.5, matching the cluster count) rests on 34 tokens and was superseded twice.
   - The Wilson "slow-manifold" decay (246→37) is mostly what any random matrix product does (417→108).
   - Despite this, the July canonical document and the August experiment index still present several of these as results.

4. **MEASURED here — four headline numbers fail checks against nulls or the files.**
   - Dead-head precision of 95–100% equals the base rate of heads that are safe to drop (88–99.7%); the 0.96 coefficient does not matter.
   - The Gemma4 "64-sample holdout" has 23 distinct samples; its 3 positives are one item, and that item was in training.
   - Attention asymmetry medians (0.38–0.58) sit at or below what random weights give (0.49–0.70).
   - The six-model table and the 9–18× random-init control have no saved artifact.

5. **MEASURED — the one causal transformer result.** Symmetrizing the most antisymmetric heads costs perplexity in GPT-2 (2.5× a random-head control) and SmolLM2 (16×), but not in Qwen2.5. A December lattice run found that a symmetric global K could not hold directed transitions.

6. **Leads for the organism, ranked.**
   1. Order and context live in a directed current, seen only by time-ordered readings. This rests on point 5 plus Lean `Cancellation` and DESIGN 11.221. Symmetrizing the current should remove order and leave item memory.
   2. Shared directions should be measured after removing the common phase, against a spectrum-matched null.
   3. The middle-depth anti-alignment seen in transformers should mark a current; a plain reciprocal settle should not show it.
   4. On U(1) phases, accumulated phase cannot hold order.
   5. Keys should matter far more than answers.
   6. Decisions near a tie should flip under small perturbations that free-state readings cannot predict.

Literature not searched.

# corpus:vortex-vacuum

Report: /Users/parzival/workspace/foundation-runs/workers_2026-11-11/corpus_vortex_vacuum.md (check scripts and their outputs are in /Users/parzival/workspace/foundation-runs/workers_2026-11-11/corpus_vortex_vacuum/).

"Splash" is **NOT FOUND** anywhere in the corpus, the Foundation worktree or the wider workspace. The matching work is the lattice-theory arc of Feb–Apr 2026: LT-105, LT-174 (the CLR with its Shannon/Fiedler term), LT-177, LT-179/180, D9 skyrmion genesis, LT-220 genesis, and the clr_bkt_soc audit. The oscillating-vacuum idea runs from papers/opus_45/coherence_energy_matter.md (Dec 2025) to COHERENCE_FIRST_FOUNDATION.md.

Findings:
1. **MEASURED:** no run has the coupling rule holding a vortex in place. Every surviving vortex was frozen, pinned by hand, or imposed by a frequency drive the D9 script itself calls "guaranteed single vortex". In the one coupled run where phases move (core pinned), the coupling profile is flat and the bulk coupling matches the no-vortex control (2.161 vs 2.172).
2. **WRONG (my static checks, using the corpus's own builders):** LT-105's "~31% irreducible dead core" is construction seams: 616 of 620 dead bonds sit where the phase field jumps by construction. LT-174's broken graph, which the Shannon/Fiedler term "repairs", is two full-width seam lines through the cores. I reproduced every dead-bond count in its table. The chiral vortex ring behind K_bulk → 16/π² leaves 27% of bonds alive in 630 pieces before any dynamics.
3. **WRONG:** the vortex-core route to g > 2 for the "electron". The corpus's own 2026-03-11 no-go, now kernel-checked as `vD_sq_ge_third`, closes it, and the living-coupling measurement gives δg = −0.108 (wrong sign). The "electron = vortex" identification is **ASSERTED**. The α headline remains known-flawed: 2/π is imported, and the formula is −28.8 ppm off.
4. **PROVED:** a bond keeps a positive coupling under the bulk CLR iff its mean alignment exceeds 4/r (`clr_bond_survives_iff`). This is the cleanest surviving result. It exists only as an untracked file in foundation-lean-check, not in the integrate2 library, even though a lab page cites it there.
5. **PROVED (toy):** `SelfWritingRing` keeps a winding under its own Hebbian bond write when 8|q| < n. Lean has nothing on 2D vortices with plastic coupling.

Cheapest re-test: redo the LT-105/LT-174 counts on a seam-free periodic vortex field (static, minutes). Separately, a small Lean lemma combining the 4/r line with ring windings.

# corpus:energy-thermo

/Users/parzival/workspace/foundation-runs/workers_2026-11-11/corpus_energy_thermo.md

Script and output: /Users/parzival/workspace/foundation-runs/workers_2026-11-11/corpus_energy_thermo/checks.py and /Users/parzival/workspace/foundation-runs/workers_2026-11-11/corpus_energy_thermo/checks_output.txt

1. **NOT FOUND: the literal claim.** No corpus file says two coupled oscillators use less energy than they need apart. The closest wording is `papers/opus_45/coherence_energy_matter.md:519`: "A single PLM involving n oscillators has E = ħω", against nħω for independent ones. That file flags the problem itself at line 480. The canon later replaced the line (`canon/v4_2026-02-14/02_coherence_energy_matter_pure_math.md:625-635`). As physics it is WRONG.

2. **PROVED here in closed form: what falls and what does not.**
   - Binding energy, free energy, entropy and zero-point energy all fall. The difference leaves once, as heat, when the bond forms. Keeping a bound pair at equilibrium costs nothing.
   - For driven rotors with friction, locking cuts total dissipation by exactly γ·N·Var(ω). Identical units save nothing, and the slower unit pays more than before.
   - With each unit's own damping, in-phase locking changes nothing and anti-phase costs more.
   - Through a shared loss channel, in-phase locking raises the loss N-fold.

3. **PROVED in Lean: coupling at equilibrium lowers entropy and sends heat out (`FiniteNudge`, `ThermalJointCoherenceAscent`).** A held current costs entropy at a rate of at least J²/s (`StationaryCirculation`). The most ordered state of the self-writing ring has zero flow (`SelfWritingRing`). No Lean file says locked oscillators run cheaper.

4. **WRONG: several thermodynamic statements in the corpus.**
   - "ΔI_H + ΔS = 0"
   - energy conserved under first-order Kuramoto dynamics
   - the negative-temperature and laser analogy
   - S = −log I_H
   - "Power ≥ T·dS_E/dt" as a metabolic floor
   - noise read as entropy export at equilibrium

   The corpus also contradicts itself: "coherent = energy efficient" (Loom Papers 03:40, ASSERTED) against "intelligence is fighting entropy".

5. **Drive documents: DERIVED, with weak evidence.** `DRIVE_SYSTEM.md` derives the internal drive of the L1 lattice; its key theorems are marked "[NEW DERIVATION — to be reviewed]". Its main support is one A/B run per arm, made after the metric was changed. The cosmic drive is ASSERTED or circular, and its quantity, composite C, has been retired.

**Replacement statement:** coupling lowers a pair's energy, not its running cost. A counter-arrow law would have to be a ledger, βW + I = ΔN + Σ. It would need a proved calibration, measured capture of stored order beating frozen-coupling controls, and a capture share that grows as stored order grows.

# compositeC:foundation

/Users/parzival/workspace/foundation-runs/workers_2026-11-11/compositeC_foundation.md

I swept the Foundation repo read-only at b73683e05: no repository edits, no git writes, no Lean build or dynamics, and d1235 untouched. My only writes were the report and two helper files in workers_2026-11-11/compositeC_foundation/. Main findings:

1. **MEASURED: retire by marking, not deleting.** 119 of the 396 Lean files import Capital.lean, directly or through other modules. They include ThermalJointCoherenceAscent (thermal_joint_coherence_ascent) and SpineNoise, both capital of record. A grep finds no product name used there, so the dependency looks build-only, but deleting or renaming would still break the build. work_registry.json:993 also cites `capital_both_required` by name.

2. **PROVED, against the brief's wording.** Lean does prove the product's ascent under conditions in five theorems, for example `capital_deriv_nonneg_of_sector_rates` and `pasCapital_monotone_of_kuramotoFlow`. Each one assumes the sign of the richness rate or holds richness fixed. What is not proved is an unconditional ascent (`positive_capital_does_not_force_nonnegative_derivative`, UCP.lean:215) or one derived from the program's dynamics. DESIGN.md:27955 ("nowhere proved") needs a qualifying later entry.

3. **MEASURED: nothing frozen blocks the edits.**
   - None of the product-capital files is one of the four frozen modules (FrozenRootFlags.lean:9-12).
   - No product-capital file has a sha256 in program/packets, and every Work pin on these files is already stale.
   - No claim or organ mentions capital, and no current organism code computes the product.
   - The cited counterexample is not a registry node.

4. **ASSERTED, one WRONG: places that still present the product as the capital or as climbing.**
   - Capital.lean:4-6 ("the quantity the whole program ascends").
   - CertifiedCoherenceGrowth.lean:135 ("canonical").
   - Ascent.lean:22-23, which still lists it as a frontier.
   - The spine doc's §4 Definition and Theorem L, and ledger rows 404 and 406.
   - README.md:75 and the Lab's physics.js:228 label.
   - OPEN_DERIVATIONS.md:88-90 is WRONG: it calls the product's ascent "PROVEN-CONDITIONAL".

5. **MEASURED: five research-backlog items (four P0, one P1) build on compensated product capital and cannot be marked.** Their content hash and a status the schema fixes to one value rule out edits, so this needs an owner decision.

**Capital of record:** `freeCapital` (rooted to the spine by `freeCapital_eq_spine`), `thermalCapital`, and the ascent laws `joint_coherence_ascent`, `coherence_ascent_on_spine` and `thermal_joint_coherence_ascent`. `oneCapital` and `nudgeCapital` are flagged mathematics only, not rooted to the spine.

**Gates:** after edits, run `foundationctl render`, then `render --check` and `check --strict`. Run `gen_views` only if a node's metadata changes.

# compositeC:papers

The worklist covers 64 entries ranked in six tiers, from the files other papers depend on down to engineering uses. No repository was edited.

**Report:** `/Users/parzival/workspace/foundation-runs/workers_2026-11-11/compositeC_papers.md`. Scratch files (match lists, the `checks.py` script and its output) are in `/Users/parzival/workspace/foundation-runs/workers_2026-11-11/compositeC_papers/`.

Main findings:

1. **CIRCULAR, and stale labels.** Canon Thm 7.1 assumes its own conclusion: its proof's first step is "exactly assumption (A10.2)" (`01_coherence_capital_product_theorem.md:740` against `:720`). Several high-traffic files still call it proved:
   - `theorem_registry.yaml:28` (LT-01: PROVED)
   - the parent copy of the spine, `COHERENCE_FIRST_FOUNDATION.md:191,340`. The foundation copy was already corrected on 2026-09-28; that text can be ported.
   - the public alpha explorable, `04-coherence-theorem.html:112` ("proven for a fixed graph")
   - `GENERAL_THEORY_v2:119` and that folder's README

   The 2024 "Thm 4.1" the spine cites is about a different quantity (normalized energy), and its proof is the energy-descent legality condition restated. The `main.tex` "Proof Details" appendix is empty.

2. **WRONG proofs.** `coherence_formalism.md:162-166` argues "both factors ≥ 0 and at least one non-decreasing ⇒ dI/dt ≥ 0". The Lean counterexample (`UniversalCoherenceProduction.lean:215`) refutes exactly that. LT-14 Cor 4.3 contradicts its own gradient formula (`:442`); a two-edge example gives 0.75 → 0.60. LT-01's "dρ/dt ≥ 0 substantially proved" rests on a theorem about mean coupling only.

3. **DERIVED, checked numerically (mine, not Lean).** As defined (Def 1.9, and as coded in `canon_metrics.py`), the feedback bandwidth B_fb is exactly 0 on every bipartite graph. The diamond lattice is bipartite, so ρ = 0 and C = 0 there. Separately, moving coupling off a bridge at fixed total lowers ρ.

4. **MEASURED.** EXP-RM-135 is registered as "VALIDATES Thm 7.1". Its saved data show final C below baseline in all 6 runs, and one THINKING seed with negative mean dC.

5. **MISATTRIBUTED.**
   - "CLR ascends C = I_φ·ρ (LT-21)": LT-21's objective is energy-based.
   - "LT-22 Capital Ascent": LT-22 contains neither.
   - "α derived from dC/dt ≥ 0": the alpha paper itself says only the CLR fixed point is used (`paper.tex:125`).

6. **Replacements.** Each entry is mapped to one of the following, with its stated limits:
   - the free-capital ascent (`joint_coherence_ascent` and its thermal/structural extensions)
   - `one_ascent` in FiniteNudge (idealised setting, no reviewer)
   - the fixed-coupling energy-descent theorem, for statements about normalized energy

   Your ruling is needed on whether C stays as an operational metric.

# review:FiniteNudge

/Users/parzival/workspace/foundation-runs/workers_2026-11-11/review_finite_nudge.md

Summary: the mathematics in `FiniteNudge.lean` is correct. Most of the claims match the Lean, but the prose says more than the Lean in several places.

1. **PROVED, and I re-derived it on paper and checked it numerically:** every main identity holds. Both the gradient and swing-average identities and the entropy ledger agree to 1e-8 or better. All 11 headline theorems use only the standard axioms; I compiled a scratch file to check. No theorem is vacuous: I showed in Lean that the ascent hypothesis can always be met. No theorem assumes its conclusion.

2. **DERIVED (my own analysis):** the ascent theorems (`finite_nudge_ascent`, `one_ascent`) are the ordinary gradient-flow identity. I proved the same step for any function and its gradient, with nothing about Gibbs states used. So the "law" holds because the capital was built as the write's potential. The real content is narrower: the write is an exact gradient at every n ≠ 0 (`nudgeCapital_path_hasDerivAt`), and the bracket is the reward averaged over the swing (`bracket_eq_average_reward`). "One function" is just adding two potentials with a free weight μ.

3. **DERIVED, checked numerically:** "at any size of nudge" hides that the objective moves.
   - The bias moves into the capital: C_n = ⟨R⟩₀ − cost + β²κ₃(R)n²/6 + O(n⁴), with κ₃ the third cumulant of the reward.
   - At large n the reward part flattens to (max R + min R)/2, which does not depend on the bonds, and the reward part of the write shrinks like 1/n.
   - At n = 0, Lean's x/0 = 0 turns the theorem into cost decay alone.

4. **WRONG:** the atlas row says "growing every bond in proportion never raises entropy" without "with the world silent". Counterexample: with λ = 1, entropy rises at +0.424. The DESIGN entry and the page keep the condition.

5. **WRONG (docstring only):** `write_eq_centeredEPContrast` says the canon's "minus" phase is the pull toward the reward. With loss = −reward, the canon's own instantiation (CenteredEPRefinesTwoSlotProtectedUpdate.lean:467-470) makes it the pull away. The identity itself is true by definition and the two updates point the same way.

6. **ASSERTED / overstated:** the ledger (and so `heatOut`) is Clausius' equality on a slow path, with zero total entropy production. The page's "total entropy still rises" and "the state grows more ordered" do not hold in this file's setting: entropy rose along the write in 326 of 400 random cases. The page cites `thermal_joint_coherence_ascent` as "the Hebbian law", but that theorem is the CLR law. The Hebbian version is `thermal_joint_ascent_hebbian`, and its cost is a factor 2 off this file's in r.

Literature not searched.

# review:SelfWritingRing

/Users/parzival/workspace/foundation-runs/workers_2026-11-11/review_ring.md

Summary:

1. **The core mathematics holds.**
   - PROVED in Lean, using only the standard axioms (I checked with `#print axioms`):
     - the ascent: dC/dt = η Σ(cos u − K/r)² + ½ Σ(Δf)²;
     - the flowing states;
     - the per-bond form, negative iff cos 2ψ > 0;
     - the trade p = 2c(r − 2c).
   - Trajectory-level stability is DERIVED (Lyapunov plus LaSalle) and MEASURED, but it is not in Lean. Lean proves only one direction of "8|q| < n".

2. **The trade is structural (DERIVED by me, checked numerically).**
   - The trade is p = (dc/dψ)². Take any ring whose write climbs the same bond capital whose phase slope sets the pull. Along its settled states dp/dc = 2c''(ψ), and the state is stable iff c'' < 0.
   - So on the stable branch more stored order always means less power, and power always peaks at the stability edge, whatever the write law.
   - I checked this on a non-Hebbian bond: 30 of 30 lags agree. Not in Lean; literature not searched.

3. **"Within one class, order and power rise together" is partly WRONG as stated.**
   - `corise` is algebra at a fixed lag.
   - R5 tests only the exactly uniform family, which reduces to a single ODE.
   - MEASURED by me: P fell during the approach in 3 of 9 perturbed starts that kept their class, once overshooting its settled value. C never fell, as proved.

4. **The headline is overstated.**
   - "A memory held in the topology": in every shedding end state, the count of negative bonds equals 2q − j exactly. The surviving flow is the winding minus the twist the write parks in negative bonds, so the bonds' signs hold it along with the topology. The ring of five keeps its winding with zero flow.
   - "Power drawn" is ASSERTED. It needs a chosen mechanical model and frame, the one-way coupler is an unmodelled supplier, and ω drops out of the dynamics entirely. The Lean scope line 54 is the honest version.

5. **The scoring is fair.** No miss was softened, and the two "MISS as worded" calls are strict. Two things are generous or missing:
   - "Items 1 to 8 supported by the numbers" goes too far: the numbers don't test item 3, the item-6 growth rate, or item 7's co-rise.
   - The record never mentions the non-uniform rest states. They are saddles. The edge is unstable to small finite kicks (MEASURED: n = 8, 4 of 4 runs shed).

6. **Proposed next model:** dK_i/dt = η(cos u_i − K_i/r) + μ f_i sin u_i. With m = μr/η, the trade persists for m < 1 and flips to co-rise for m > 1, though the bonds diverge and need a saturating cost. Fast writes add an oscillatory instability. Closure criteria L0–L4 are in the report.

# review:lever

/Users/parzival/workspace/foundation-runs/workers_2026-11-11/review_lever.md

The lever's read stands as reported. I recomputed every judged number in 11.237 from the saved files, every line was scored as preregistered, and no run was dropped. A confirmation design and its cost are in the report, section 6.

1. **MEASURED — the numbers.** Every number in 11.237 matches `d1233/judge_lines.txt`, and my own recomputation from the law, wear and key-step files gives the same digits. The judge was committed in d8bfa76f1 at 22:37:14, 17 s before the driver started, and has not changed since.

2. **MEASURED — the trivial readings fail.** Keys are still learned by the trace: thousands of tuning-window changes, births 138–172, young target keys reach 0.99. The vanished accept-nothing searches are accepted by their own home, not turned into births. The bar and the maturity count are unchanged. One gap: K-C2 does not test the tuning-window clause 11.233 lists (D 26993); it holds only by code reading. K-C3 checks that the switch is on; it is not separate evidence about wear.

3. **MEASURED — what 11.237 under-reads.**
   - The +0.034 at 96 comes entirely from seed 106; on seed 105 the lever is below as built (0.902 against 0.915).
   - Late, the lever runs vary far less: within-seed sd 0.0065 against 0.021 as built at 256.
   - Lever keys give a direct measure of the wear law's first term: median r·n is about 1.27 against the fitted 1.01. The WEAR verdict is unaffected.

4. **DERIVED — the claim "wear causes the accept-nothing searches".** This rests mainly on 11.229, not on these runs. The title "learning is not lost" overstates: the lines can only see losses of 0.08 / 0.03 / 0.03 or more.

5. **MEASURED — the early floor.** Main-path accept-nothing counts were split from recruitment-search counts using the saved counters. To 24 per combination the two arms are equal (7.7 against 8.1 main-path a run; about a third of the total are recruitment searches). They split by 48 (2.5 against 6.1, p ≈ 0.001), so as-built wear starts there, not "from about 96". The young-key explanation **cannot be tested from saved files**: the training trace does not record acceptance.

6. **Confirmation design.** Fresh seeds 1501–1506 at 32 back with both arms; the lever at 64 back on 1301–1308, compared with the existing as-built runs on the same seeds; K = 32 on fresh seeds 1701–1704 with both arms; the Gate on 101–104 (as launch guard) and 1801–1808. About 231 core-hours, roughly 31 h on 8 workers; a lean variant is about 25 h.

# law:data-first

Report: `/Users/parzival/workspace/foundation-runs/workers_2026-11-11/law_data_first.md` (scripts and outputs in `.../law_data_first/`)

1. **MEASURED: the key-wear law is the only stage-2 depth-scaling prediction that has held out of sample.**
   - The law: r = 1.01/n + 2.572e-5·n. It held on 12 unseen organisms (K1) and on 14 organisms at 64 back, 8 of them fresh seeds (K6a).
   - Its accept-nothing forecast, made from the filler sequence alone, held on 14 of 14 (K6b).
   - Its cause is measured (11.230), and the lever removes the growing term (11.237).
   - Scope: FCXP0KS, V16, 2,000–14,000 hearings. It runs slightly high at 64 back on 14 of 14 runs.
   - Also held at 64 back: L4′ and L5′ (race and answers unchanged at matched accuracy), H-BOUND, and physics.

2. **WRONG: every depth form fitted on 16–32 back missed 64 back on the low side.**
   - Power: 0.814 predicted against 0.916 measured at P120 (z +6.0).
   - Log and linear: z +4.1 and +9.7.
   - The re-read's forecasts were also below the result at P48, P96 and P120.

3. **DERIVED, post hoc: the measured curve flattens after 32 back.**
   - P*(0.80) is 63, 76, 86 and 89 per combination at 16, 24, 32 and 64 back (development seeds). Fresh seeds at 64 back need 110.
   - Per doubling of depth: +0.44 (se 0.15) from 16 to 32, but +0.05 (se 0.13) from 32 to 64. Both seeds show it.
   - The difference between the two seeds is as large as the whole 16-to-64 cost.
   - V16's vocabulary fills by about 32 back, so the flattening may belong to the world, not to depth.

4. **DERIVED: fitted on 16–64 back together, every two-parameter form survives except "no depth cost".** That covers power (β 0.236, 90% 0.18–0.29), log, linear, saturating, and the share-driven forms. The form is not identified.

5. **Claimable today:** the wear law and the two link invariances. For accuracy there is a measured depth curve, not a law.

6. **One rung could earn a law, but not its form.** 128 back on 12 new fresh seeds, each also run at 64 back, at P120.
   - It would test the power law fitted on 16–64 back.
   - Predicted paired step c(128) − c(64) = +0.236, 90% [+0.080, +0.374].
   - On the development seeds: 0.840 [0.749, 0.916] at P120, P*(0.80) = 110.
   - It cannot tell power from saturating (overlapping intervals).
   - Key wear would enter learning at 128 back, so the rung needs the lever or a wear covariate.
   - Michael has deferred the 128-back rung until the fast kernel.

**NOT FOUND:** H-LINK1 and H-LINK3 judged at 64 back. I computed both; both hold.

# law:mechanism-first

I wrote the full report to `/Users/parzival/workspace/foundation-runs/workers_2026-11-11/law_mechanism_first.md`. No organism runs, nothing under d1235 touched, literature not searched. Scratch scripts and outputs are in `/Users/parzival/workspace/foundation-runs/workers_2026-11-11/law_mechanism_first/`.

1. **MEASURED: 64 back cost almost nothing over 32 back on the same seeds.** Paired by (seed, tag), C64d minus L32 is +0.012 at P48 and −0.020 at P96 (se 0.03). The depth shift from 32 to 64 is 0.009 per doubling; the fit used 0.439 [0.30, 0.59]. The fit got the form of the depth term wrong; the miss is not noise.

2. **MEASURED, mechanism DERIVED: the context is handed from band to band.** It sits in bands 2-3 at 16 back and bands 4-5 at 64 back. Band 5's share of its own band rises with depth, 0.04 to 0.19, because longer trials space out strikes of the other contexts' homes. A model built from AdaptationHorizon's deviation, a floor of 1/6 and that crowding, with one constant fitted on 16-32, predicts the 64-back share within 1-9%. I chose its form after seeing the 64-back bands. With no slowest band the share stays flat (±5%), giving cost ∝ number of bands, O(log D).

3. **MEASURED: past 32 back, nothing else grows.** The vocabulary is full (15-16 fillers), families and slots are flat, and row efficiency is 0.44 at 32 and 0.47 at 64 (P96). The reading's learning rate fell only ×0.94.

4. **PROVED, premise fails (MEASURED).** `kernel_depth_cost` (at least 2× writes per doubling) and `as_built_cost` (at least 3× from 32 to 64) are true theorems whose premises V16 violates: the share ratio is 0.81-0.87. DepthLaw's certificate is a lower bound and stands; the fitted point law does not.

5. **DERIVED: the lever removes the law's horizon, not its exponent.** As built, filler key age at the learning point grows ∝ D. The record's own wear forecast gives 0.19-0.27 of searches accepting nothing over P96-120 at 128 back, and 0 with the lever.

6. **Prediction (DERIVED; would need new Lean: closed-form `dev`, crowding moments, hand-off share, `log_budget`).** At 128 back, seeds 105/106 × tags 0-2, P120:
   - mean accuracy 0.86 [0.77, 0.94], with and without the lever (difference ≤ 0.05);
   - P*(0.80) = 104 [91, 117], against the old fit's 0.646 and P* 158;
   - band 5's share above band 4's at P96, the reverse of 64 back.

# law:test-design

/Users/parzival/workspace/foundation-runs/workers_2026-11-11/law_test_design.md

1. **No law can be claimed today, on any clause of 11.213.** MEASURED / NOT FOUND.
   - H-LINK2, H-LINK4 and H-LINK5 failed on the soft ladder (DESIGN 23316-23320). L2' failed at 64 back on both cells (26715). H-CONFIRM-dev missed high (0.916 against [0.730, 0.899], 26692).
   - DepthLaw's certificate is conditional: its link hypotheses are measured, not proven, and ε has no law (DepthLaw.lean:1083-1098; 20437-20443).
   - I found no ruling that the soft answer gain is physics (21556, 21812). The lever is unruled too (27931).

2. **On the development seeds, depth costs almost nothing past 32 back.** MEASURED (post hoc, my inversion of saved checkpoints).
   - The log2 half-way budget is 5.59, 5.78, 6.00 and 6.01 at 16, 24, 32 and 64 back. The local exponent from 32 to 64 is +0.18 on seed 105 and −0.04 on 106; the fit assumed 0.439.
   - The learnable rate x_read is flat from 24 to 64 back. That is why C64d missed high. C64f "held" because two errors offset: the cost was over-predicted, and the fresh seeds are slower (6.26, sd 0.33).

3. **The 16-32 back cost coincides with the filler vocabulary filling up.** DERIVED. Each world has one fixed 16-item middle per seed. It holds 9-12 distinct items at 16 back and 15-16 from 48 back on. This is the worst referee objection: the exponent may be the world generator's, not depth's.

4. **Within 16-96 back the test cannot fix the form.** DERIVED (simulation with measured variances). With 8 fit seeds and 8+8 confirmation seeds at 96 back, a true power law passes 0.86. A cost that stops at 64 back still passes 0.73-0.77. A pass can earn an exponent and a confirmed budget over 16-96 back, not scaling beyond 96.

5. **Proposed program.** DERIVED (timing model reproduces logged run times within about 10%).
   - The 11.214 form is fixed now, with LAW and BOUND tiers and a stopping rule.
   - Fit rungs are 16, 32 and 64 back on the lever's fresh seeds. Confirmation is at 96 back on those seeds and on 8 new ones.
   - The law program must be frozen before the lever confirmation launches. The lever's other depth should be 64 back.
   - One added control: a constant-vocabulary world at 16 back, about 19 worker-hours. It decides whether the claim may say "depth".
   - Total is about 550-730 worker-hours, of which about 250 are the law's own.

