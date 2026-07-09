# The Engine Readout (Mouth), As-Built — and Its Measured Failure Modes

**R5 — corpus/code survey.** 2026-07-08. Scope: exactly what readout machinery exists in
`lattice_engine/` that maps a settled lattice state → a discrete token, how it is represented,
how it was trained, the numbers it hit, and its specific failure signature. This is the concrete
substrate any new readout candidate must beat.

**Discipline note.** This is a *documentation* survey of already-committed engine code + already-frozen
foundation verdicts — no new scoring run, so no new both-way frozen token is minted here. Every claim is
tiered and carries a `file:line` or `sha` on disk (INTEGRITY SCAR: all citations below were read before
being written). Historical PPL/cloze numbers from the Feb–May engine arc are tiered **CARRIED** (journal
claims, not re-verified at foundation VERDICT scale); the foundation verdicts (`9b9b6d9`, `062cd39`, …)
are tiered **MEASURED (frozen token + sha)** as recorded in `STATE.md` / `HANDOFF_JUDGMENT_2026-07-06.md`.

---

## 1. What the readout IS — the exact representation

The engine's readout is the **Mouth**: the `d_s` speech-control drive by which L1 steers L0's
sampling. It is **not** a decoder that emits a token directly; it emits an **additive vocab-size
logit-bias vector** that is added onto L0's own logits before sampling. The token is then whatever
`argmax`/sample of `(L0_logits + mouth_bias)` selects.

- **Machinery:** `LivingLatticeMind` (`lattice_engine/src/living_mind.rs:265`), whose per-step
  output is produced by `generate_bsucc()` (`living_mind.rs:768`).
- **Application site:** `generate_bsucc(&l1, vocab_size)` → scaled by `mouth_scale` → added into the
  logit bias in `generate_metal.rs:1404-1420`; the L0 forward + B_succ addition is the two-step
  organism loop documented at `organism.rs:194-254` (`logits[t*vocab + v] += bsucc[v]`,
  `organism.rs:242-254`).

### 1.1 The blend — three summed channels, all vocab-size

`generate_bsucc` (`living_mind.rs:768-889`) returns `Some(vec![f32; vocab_size])` (or `None` if
degenerate), formed as the sum of up to three channels:

```
out = w_kq · KQ  +  w_mom · mom_scale · MOM  +  ACC          (living_mind.rs:849-874)
```

1. **K_Q aggregate** (`KQ`, vocab-direct): `l1.aggregate_kq_token_bias(vocab_size)` —
   `Σ_q effective_strength(q)·b_succ_template_q` over active templated questions seeded into L1's
   QuestionStack by GapMonitor (`living_mind.rs:756-757, 778`). Contributes zero when no question is
   active (`n_templated == 0`).

2. **Phase-momentum projection** (`MOM`): a **2-layer MLP** on the L1 phase signature
   (`PhaseMomentumProjector`, `phase_momentum.rs:99`):
   ```
   hidden = relu(W_in · l2normalize(x) + b_in)   // [hidden_d]
   MOM    = W_out · hidden + b_out                 // [vocab_size]
   ```
   (`phase_momentum.rs:8-9`, forward at `:160-179`, dims at `:100-110`).
   - **Input `x` = the settled-state signature.** Default `PhaseInputMode::Delta` feeds
     `l1.last_phase_delta()` — one scalar `|Δθ|` per node per band (`living_mind.rs:72-75`,
     `build_projector_input` at `:232-259`). This is the **information-poor** default ("only encodes
     the magnitude of phase change per node", `:73-74`). `ThetaSinCos` (apr72+) feeds `(sinθ,cosθ)`
     per node — 2× dims, preserves actual phase position (`:76-80`).
   - **Dims (canonical):** `input_dim` ≈ L1 max node count, `hidden_d = 32`, `vocab_size ≈ 50257`
     (GPT-2 vocab; see MouthState test `mouth_state.rs:186`). The low-rank `input_dim×32×vocab`
     factorization is deliberate — a direct `n_active×vocab` projection was rejected as too large
     (`phase_momentum.rs:27-36`).
   - **When L1 hasn't stepped** (empty phase delta) `MOM` falls back to `b_out` (zeros at init),
     `living_mind.rs:820-825`.

3. **B_succ accumulator** (`ACC`, apr73+ / EXP-103 port): a slow-moving vocab-size unigram-conditional
   bias, KL-trained toward observed-token distributions (`living_mind.rs:159-187, 273-278`). Added
   only when `accumulator_enabled` and (crucially) **suppressed in ASKING mode** (`:861-874`).

**Blend weights** are sigmoid-normalized from `kq_weight=0.3, mom_weight=0.5` → post-normalize
`≈(0.48, 0.52)` (`living_mind.rs:827-834`), and in v1 are **frozen — no online update**
(`living_mind.rs:54-55`).

### 1.2 Serialized readout state — the "warmed mouth"

The entire trained readout is captured in `MouthState` (`mouth_state.rs:66-108`), a magic-prefixed
(`LM_MOUTH_V1`) bincode sidecar so `generate_metal` can answer in real time instead of replaying
2000-5000 warmup steps (`mouth_state.rs:1-8`). It carries: the projector `(W_in,b_in,W_out,b_out)`
+ dims (`:88-94`), the `b_succ_accumulator` (`:97`), and the active templated questions (`:107`).
Round-trip via `from_mouth_state`/`to_mouth_state` (`living_mind.rs:357, 431`) — the **apr81-v2
mouth co-evolution** path (`--resume-mouth`, `train_metal.rs:910-916`) so the mouth keeps evolving
across resume boundaries alongside the substrate.

---

## 2. How it was trained

Three distinct training signals exist; **the v1 default is (0) — frozen.**

0. **Frozen random init (v1 default).** Xavier-uniform weights, *no* online learning
   (`phase_momentum.rs:40, 117-143`). The only "signal" is that distinct phase trajectories produce
   distinct projections, breaking apr53's self-aggregation degeneracy on the phase channel
   (`phase_momentum.rs:40-46`). The readout itself learns nothing.

1. **CE-on-observed-token SGD** (apr69+): `train_with_token()` → `sgd_step_ce()` — one supervised
   cross-entropy step of the projector against the observed next token, using the *same* forward
   graph the inference path uses (`living_mind.rs:911-928`, `phase_momentum.rs:237-288`). This is the
   "map L1 phase pattern → next-token distribution" supervised path.

2. **KL self-distillation** (LM-24): `train_with_distribution()` → `sgd_step_kl()` — softmax-tempered
   distillation from a canonical-retrieve aggregated target (`living_mind.rs:939-955`).

3. **Accumulator KL-SGD** (apr73+ / EXP-103): `update_accumulator()` — `(p − target)/τ` KL gradient
   on observed-token counts, gated on coherence `≥ gate_threshold`, with L2 decay + max-norm clamp
   (`living_mind.rs:636-749`).

---

## 3. The numbers it hit

| Metric | Value | Tier | Source |
|---|---|---|---|
| Cloze top-128 lift (9.5M model, LivingLatticeMind blend) | L0 35.5% → **89.5%** (+71pts over gauge-only) | CARRIED (2026-03-17 journal) | `living_mind.rs:43-46` |
| Mouth win rate / PPL (as-audited, 2-layer MLP on `last_phase_delta`) | **0.510 win rate, ~10% PPL** | HYPOTHESIS (bottleneck), indicted | `LIVING_MIND_ARCHITECTURE_2026-07-06.md:130` (row 18) |
| L0-CLR readout, backprop-OFF (Python `sparse_clr.py`, CanonCLR every 5 steps) | **−46% PPL** | CARRIED (EXP-103) | `l0_clr.rs:11-12` |
| L0-CLR readout, Rust apr-q1 port (frozen branch) | **plateaus F1 ≈ 0.025** (regression) | CARRIED | `l0_clr.rs:16-19` |

Note the two rows are the **−46%-then-regressed** story: the Python prototype hit −46% PPL with
backprop off, but the Rust `apr-q1` port plateaued at F1≈0.025 **because the entire frozen-branch
CLR pathway was absent** — parity was then restored to the canonical Shannon-CLR form (LT-174),
`l0_clr.rs:16-19`. (This is the L0 attention-K readout, adjacent to but distinct from the L1 Mouth.)

---

## 4. The specific failure signature — it FAILS TO OVERRIDE the base logits

The dominant, load-bearing failure is **not** saturation or collapse. It is a **magnitude /
information mismatch**: the readout's bias is too weak — or too information-poor — to move L0's
softmax, and two independent amplification hacks were bolted on precisely to compensate.

### 4.1 The magnitude wall (softmax-drowning)

Xavier-init projector output lands at magnitude **~0.18**, but at `vocab=50257` the softmax needs
**~log(50257) ≈ 11 nats** of magnitude to be non-uniform. So `softmax(b_succ)` stays uniform →
the leave-one-out gradient in `flavor_b_bsucc_sgd` is **≈ 0** → nothing learns
(`living_mind.rs:128-137`, `:836-841`). Fixes were pure amplification:
- **`mom_scale` boosted to ~50-100** to force `MOM` into the regime where softmax differentiates
  (`living_mind.rs:128-137`).
- **Accumulator `max_norm = 20.0`** — explicitly "the boost strength **required to override base
  model's logits at vocab≈50K**" (`living_mind.rs:176-177`), validated to dominate L0 logits only at
  norm ~20 (`:846-847`).

This is the concrete "**fail to override base logits**" signature: absent artificial amplification,
the readout bias is drowned by L0's own logits.

### 4.2 The unigram-vs-phase collapse (apr69b zero-input control)

The `zero_phase_input` control (`living_mind.rs:138-155`) exists because of a real suspicion: with a
zero input vector, `W_in·x` is bypassed and only `b_out` receives gradient — the projector **degrades
to a pure unigram (vocab-bias) learner**. If the zero-input run matches the live run, "the gain is
pure unigram from `b_out` and **L1 phase contributes nothing predictive**" (`:148-152`). The
`last_phase_delta` (single `|Δθ|` per node) is flagged in-code as information-poor (`:73-74`) — the
readout may be learning a next-token unigram prior, not decoding the settled state.

### 4.3 The physical info-loss at L1 (the foundation verdicts)

Two independent foundation measurements confirm the readout — not the substrate — is the bottleneck,
and that the loss is **physical, not merely under-trained**:

- **`9b9b6d9` SUBSTRATE-NOT-READOUT** — the best *structured* readout of a **static settle** misses
  the routing margin: **Δ+0.036 ≪ 0.15** (`HANDOFF_JUDGMENT_2026-07-06.md:253-254`;
  `LIVING_MIND_ARCHITECTURE_2026-07-06.md:130` row 15 records the paired structured 0.155 < margin
  0.15). A better readout of the same settle cannot close the gap.
- **`062cd39` DG-FAILS-INFO-ABSENT** — even the **supervised upper bound** cannot lift `d′` off
  **~1.0 at the L1 readout**; the invariant key is simply not present at L1
  (`STATE.md:67`, `HANDOFF_JUDGMENT_2026-07-06.md:249`). NB: this is info *absent at L1*, distinct
  from the rolling-EP finding (§4.4).

The first-principles cancellation theorem (`LIVING_MIND_ARCHITECTURE_2026-07-06.md:34-40`) explains
*why* naive readouts of a fixed-K critical medium fail — attention's asymmetry cannot live inside an
energy — which is the theoretical load-bearing reason the Mouth can't be rescued by tuning alone.

### 4.4 The distinction that matters for the new candidate

The rolling-EP smoke (referenced in the R5 brief; `experiments/ep_kuramoto/rolling_ep.py`, committed
`e9b33aa`, READ-ONLY) shows the **substrate CARRIES the signal** — an MLP head reads **0.825 at Δ=1**
— while the **emergent codeword-decode reads only 0.70**: *info present, physically-not-decodable* by
the emergent readout. Combined with `38d8d39` SETTLE-TIMECOURSE (info routable at the L0 **drive**,
d′=10.85, but absent from the L1 reservoir; `STATE.md` row 7 / `HANDOFF:*` item 7), the picture is:

- the signal exists at the **input drive** and in the **coupling manifold** (WORLD_I sep +0.092,
  discarded by a histogram key — `reference_l0_manifold_world_i`);
- the settled L1 reservoir + the current histogram/`last_phase_delta` readout **discard it**.

**So the failure is: information-lossy readout of the settled state, masked by amplification hacks —
not a saturating or collapsing decoder.** A new candidate must beat, concretely:
1. the **0.510 win-rate / ~10% PPL** as-audited Mouth (`ARCH:130` row 18);
2. the **Δ+0.036 ≪ 0.15** structured-readout-of-static-settle margin (`9b9b6d9`);
3. the **d′ ~1.0** supervised ceiling at L1 (`062cd39`);
4. the **0.70** emergent-decode vs **0.825** MLP-head gap at Δ=1 (rolling-EP `e9b33aa`);

and it must do so **without** relying on the `mom_scale≈50-100` / `max_norm=20` amplification (§4.1),
i.e. it must read the settled state's *content*, not merely shout a unigram prior loudly enough to
override L0.

---

## 5. Kernel to build on (from the R5 brief, for the successor design)

`BindingRelaxation.lean` (settle = clamped relaxation), `Growth.lean`, `NestedDepth.lean` (NPD),
`R0Interval.lean` (R₀(2/π)=0.30320246), `Fiedler.lean`, `ModeMap.lean`, `EntropySpectrum.lean`.
The engine's own precedent to supersede: `living_mind.rs` (the `b_succ` logit-bias Mouth) and
`l0_clr.rs` (−46% PPL bp-off, regressed at the readout).

---

### File:line index (verified on disk 2026-07-08)

- `lattice_engine/src/living_mind.rs:265` LivingLatticeMind struct · `:768-889` `generate_bsucc` blend
  · `:849-874` three-channel sum · `:72-80,232-259` phase-input modes · `:128-137,176-177,836-847`
  magnitude/override hacks · `:138-155` zero-input control · `:636-749` accumulator KL-SGD ·
  `:911-928` CE train · `:357/431` mouth (de)serialize · `:43-46` 89.5% cloze
- `lattice_engine/src/phase_momentum.rs:8-9,99-143,160-179` projector MLP · `:40-46` frozen-init v1 ·
  `:237-288` `sgd_step_ce`
- `lattice_engine/src/mouth_state.rs:44,66-108` MouthState format + fields
- `lattice_engine/src/organism.rs:194-254` B_succ→logits application
- `lattice_engine/src/l0_clr.rs:11-19` −46% PPL bp-off then Rust regression
- `lattice_engine/src/bin/generate_metal.rs:1404-1420` mouth_scale · `mouth.bin` load
- `lattice_engine/src/bin/train_metal.rs:910-916` `--resume-mouth` co-evolution
- `foundation/docs/LIVING_MIND_ARCHITECTURE_2026-07-06.md:34-40` cancellation theorem · `:130` rows 15,18
- `foundation/docs/HANDOFF_JUDGMENT_2026-07-06.md:249,253-254` DG-info-absent, SUBSTRATE-NOT-READOUT
- `foundation/STATE.md:67,78` verdict ledger rows 5,7 (`062cd39`, `38d8d39`)
