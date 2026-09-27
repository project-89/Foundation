# QC-1 thesis test: does coherence capital on the meta-oscillator quotient track learning? (pre-registration)

**Status:** frozen before the registered run. Step 1 of the order agreed with Michael on 2026-09-27 ("Sure lets do
all that"): test the thesis cheaply on data the program already has, before building world W1.

## The thesis being tested

The program's foundation is that intelligence is coherence-capital growth: capital = phase alignment × structural
richness, where richness includes nested phase-locked depth (NPD, clusters that lock and act as meta-oscillators
coupled to other clusters). The v0.3 registered run (Decision 5399aaf3) found that the canonical instrument did not
track learning:

- canonical NPD was 0 at every checkpoint once training started, because the sensory and output layers bond to
  everything and bridge every cluster;
- in modular bodies canonical C fell while accuracy rose, because global alignment dropped as modules spread apart
  (meta-PAS 0.81 → 0.58 in modular-herm, learning-specific).

The reflection asked whether a capital that can see engaged, segregated, nested structure tracks learning. QC-1
builds that capital from the canon's own objects only. It adds no new free parameter.

## Canon sources (read before the instrument was written)

| Object | Source |
|---|---|
| Canonical capital C = I_phase · N_active · K̄ · B_fb · (1 + β·NPD) | LT-01; vendored `v03/canon_metrics.py` (sha256 ab6c26c1…), dials unchanged |
| Meta-oscillator phasor Z_I = Σ m_a e^{iθ_a} | `WeightedDirectedQuotient.lean` `clusterPhasor` |
| Quotient coupling K_IJ = Σ_{a∈I,b∈J} \|C_ab\| | `KuramotoTopologyTransport.lean` `pushforwardCoupling` |
| Lock quality of a block | `ApproximateLockedQuotient.lean` (lock radius); τ* = R0(2/π) as the lock threshold |
| Energy-reserve alignment (ceiling − Kuramoto energy) | `OscillatoryCoherenceCapitalGrowth.lean` `energyReserveAlignment`; normalized as `canon_metrics.compute_I_H_compat` |
| Alignment is abstract in the capital composite | `UniversalCoherenceProduction.lean` `npdCapital`, `nestedCapital` |
| Three different NPD objects; the uncapped effective rank | `docs/NPD_COMPLETE_2026-07-07.md` §1 (open question 4: should depth reward use effective rank?) |
| NPD_spec and effective rank | `lattice_engine/src/npd.rs` (uncapped G3 default; sha256 4b27db6d…) |

## Instrument (see `quotient_capital.py` for the exact code)

For every checkpoint state, three families of numbers are computed:

1. **Canonical full-graph panel.** C and its factors, exactly as LT-01 defines them. This replicates the v0.3
   readout, and applies it for the first time to v0.5 with the actual amplitudes |w|.
2. **Quotient panel (PRIMARY: `Q_C`).**
   - Partition: each hidden module (v0.3 modular) or register (v0.5) is one block. P and L units are singletons.
     The v0.3 dense body uses the same 4 index groups as the matched reading. A flat body has no hidden units, so
     its quotient is the full graph.
   - Block state: phase arg Z_I; activation s_I = |Z_I|/|I|; lock |Z_I|/Σm.
   - Canon C is then computed on the quotient graph with pushforward couplings, by the unmodified canon code.
     This includes the canon's own recursive NPD on the quotient.
3. **Energy alignment and structural depth.**
   - Energy alignment I_E = −H/H_max, using the Hermitian energy the organism actually descends. It is gauge-aware:
     a pair locked at its bond's preferred offset counts as aligned.
   - The Lean composite C_EQ = I_E · ρ_Q.
   - effective_rank and NPD_spec of the |C|-Laplacian, on the full and the quotient graph.

The one declared construction is the partition. With every block a singleton, the quotient panel reproduces the
canon panel to a relative error of 3e-11 (`smoke.py`).

## Data: observational replay of registered runs

| Version | Registered run | Replayed jobs |
|---|---|---|
| v0.3 | lmw2-9ffaf12f (Candidate 0abd1830, Decision 5399aaf3) | all 90 (6 bodies × 3 roles × seeds 1–5) |
| v0.5 checkpoint | lmw2-a2c0beb3 (Candidate 7244008f, Decision dd641ef7) | the 40 oscillator jobs (v05-seg-crm and gaussian-twin × 3 roles; v05-no-hold and v05-shared-read native; seeds 1–5) |

KV and reservoir have no oscillator state and are not replayed.

The replays run the unchanged `gate.run_job` of each version, in separate processes. The two versions share module
names, so they cannot run in one process.

- **v0.3:** only the gate's `measure` hook is replaced. It regenerates the registered checkpoint states from the same
  RNG streams, recomputes the registered canonical readout, and adds QC-1.
- **v0.5:** `train` is wrapped to measure before a set, then every 16 episodes per cue, from dedicated RNG streams.
- **Measurement isolation:** measurement never touches org.rng, org.C or the learner.

**Replay fidelity (hard requirement).** Every replayed job must reproduce its registered values exactly:

- `final_checkpoint_sha256`, which covers the organism's RNG state;
- the rung accuracies A_pre, B_pre, A_after_A, B_after_B, A_after_B and A_restart_process;
- for v0.3, every registered capital readout.

Any mismatch makes the result INVALID.

**Dry run disclosure.** Before this document was frozen, a dry run replayed seed-1 jobs to check fidelity:

- v0.3: flat-real and modular-herm, native and frozen;
- v0.5: seg-crm (all roles) and shared-read native.

Only the fidelity flags were read; the QC-1 values were not inspected, and the dry-run outputs were deleted. The
registered run recomputes everything.

## Criteria (frozen; `analyze.py`)

For each run:

- dC = capital at the after-A checkpoint (label A_96) minus capital before learning (v0.3 `pre`, v0.5 `A_0`), on
  cue-driven states (A cues, 4 noisy masked presentations each; the primary family);
- dA = A_after_A − A_pre.

**T1, control specificity.**

- Scope: each body or arm that has same-seed shuffled and frozen controls and whose native mean dA ≥ 0.10 (a
  "learning" unit).
- Per seed: dC_native > dC_shuffled and dC_native > dC_frozen.
- A unit passes with at least 4 of 5 seeds.
- A version passes when at least 2/3 of its learning units pass.
- By the registered accuracies, the learning units are all six v0.3 bodies (native mean dA 0.41–0.62) and, for v0.5,
  v05-seg-crm. The gaussian-twin's dA ≈ 0, so it is not a learning unit.

**T2, tracks capability.**

- Spearman rank correlation between dC and dA over every oscillator run of the version, natives and controls
  (v0.3 n = 90; v0.5 n = 40).
- Pass: ρ_s ≥ 0.5 and one-sided permutation p ≤ 0.01 (10,000 permutations, seed 20260927).

**Token (primary `Q_C` only):**

| Token | Condition |
|---|---|
| `QC1_TRACKS_LEARNING` | T1 and T2 pass in both versions |
| `QC1_DOES_NOT_TRACK` | all four checks fail |
| `QC1_PARTIAL` | otherwise |
| `INVALID` | any fidelity failure |

**Secondary quantities** (description only; no token): these are reported under the same T1 and T2 computations, in
the cue family, the rest family, and the structural (state-free) family.

- the canonical full-graph C and every factor;
- C_EQ, I_E and I_E_amp;
- quotient NPD and level-0 cluster count;
- hidden-block lock and activation;
- effective rank and NPD_spec.

These show which ingredient of capital moves with learning, whatever the primary token says.

## Prior expectation (stated so it can be wrong)

I expect Q_C to fail T1 in at least the modular v0.3 bodies. The quotient keeps the modules as meta-oscillators, but
its alignment is still global PAS, and learning spreads the modules apart. I expect the energy alignment I_E, and
therefore C_EQ, to separate native from shuffled better, because a consistent world lets the couplings and the
states agree, and a shuffled world does not. If Q_C passes, the canonical capital was only blind to the quotient;
the alignment term would not need to change.

## Claim ceiling

This is an instrument study on replayed toy runs: max rung 0, with no capability, growth, substrate, or physical-law
credit. A pass says only that this capital readout co-moves with learning in these two registered runs. It does not
say capital causes learning, or that ascending it would produce learning.

It links to LMHYP-0031 as `instrument` (primary): it builds and exercises a nested-depth and capital instrument.
LMHYP-0031's own capacity claim is not tested.
