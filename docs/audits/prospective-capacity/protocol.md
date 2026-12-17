---
doc_id: foundation-prospective-capacity-protocol-001
version: 1.1.0
last_updated: 2026-12-17
status: preregistered
author: Gemini 4 Neon
contributors: [Astra]
parent_docs:
  - doc_id: foundation-viable-alternatives-001
    relationship: follows
child_docs: []
related_docs:
  - doc_id: foundation-prospective-capacity-laws-001
    relationship: tests
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordCLR, prospective capacity, wave probing, variational gate, coherence capital]
last_sync: 2026-12-17
sync_notes: R1-revised preregistered protocol incorporating all Astra P0/P1/P2 fixes before clean lock.
---

# Can an above-threshold living lattice keep multiple pathways alive and steer via remote phase waves?

We proved in [ProspectiveCapacity.lean](../../../Tools/ProspectiveCapacity.lean) that a living
bulk-CLR hub sharing a static unit contact budget across $M$ competing pathways admits simultaneous
positive resting equilibria with zero external power if and only if $r > 4M$, and that active
near-zero log-growth can exceed idle log-decay if and only if $r > 8$. Here we test those
thresholds empirically on a genuine 16-node living coupled-oscillator lattice with no external
standby power, no switching clock, and no future lookahead.

We separate four distinct claims on this deterministic mechanism panel:
1. **Extended-horizon probe survival:** Do lightweight self-sustaining probes survive 10 idle
   lifetimes (`T_prep = 240`) with no measurable secular decay when above the aligned floor
   ($r > 4M/\epsilon$), while decaying below the survival floor at $\epsilon = 0.4$ and $\epsilon = 0$?
2. **Autonomous reversal and counterbalanced lure resistance:** When hidden two-hop frustration
   breaks an active bridge (Panel A) or sits behind a stronger deceptive lure with counterbalanced
   rival decoys (Panel B), does the living lattice stably commit to the consonant pathway?
3. **Linearly-stable causal mediation:** Does physically cross-wiring the two rival downstream
   modules (`rival_swap`) stably redirect commitment to the opposite rival, while a reciprocal
   magnitude-matched detuning sign sham (`rival_sign_sham`) preserves intact choice?
4. **Honest economics:** Does keeping whisper-quiet probes open earn a net paired capital advantage
   in changing worlds (Panel A), and what steady-state opportunity cost does it pay in calm/immediate
   worlds (Panel B)?

## Technical Details & Receipts

### 1. Living-Lattice Architecture (`Tools/wave_probing.py`)

- **Graph (16 nodes, 27 living edges):** A cohesive 4-node $K_4$ Core (nodes `0..3`, hub port at
  node `0`) connected via 3 hub bridges `(0, u_m)` to $M = 3$ cohesive 4-node $K_4$ downstream
  modules `(u_m, v_m, a_m, b_m)`.
- **Intrinsic frequencies:** Core nodes (`0..3`) and all three 1-hop interface nodes `u_m` ALWAYS
  have $\omega = 0$. All hidden detuning sits strictly on 2-hop/3-hop interior nodes `(v_m, a_m, b_m)`.
- **Canonical dynamics (zero external standby power, zero oracle, exact log-$K$ integration):**
  - Conserved unit hub gates: $g_m = \epsilon / 3 + (1 - \epsilon) x_m$ with $x \in \Delta_2$.
  - Phases ($S^1$ Clifford Mother Primitive): $\dot{\phi}_i = \omega_i + \sum_j W_{ij} \sin(\phi_j - \phi_i)$
    where $W_{0, u_m} = g_m K_m$ on bridges and $W_e = K_e$ on all 24 internal edges.
  - Living couplings (bulk CliffordCLR integrated in $\ell_e = \log K_e$, $K_e = e^{\ell_e} > 0$,
    using exact small-$K$ Taylor expansion for $R_0(K)/K$ below $10^{-4}$ so no artificial floor
    biases sparse decay down to $e^{-650} \approx 5 \times 10^{-283}$):
    $\dot{\ell}_m = \eta [g_m \cos(\phi_{u_m} - \phi_0) (R_0(K_m)/K_m) - 2 / r]$ on bridges (`η = 0.5`),
    $\dot{\ell}_e = \eta_{\text{int}} [\cos(\Delta\phi_e) (R_0(K_e)/K_e) - 2 / r_{\text{int}}]$ on
    all 24 internal edges (`η_int = 0.5`, `r_int = 24.0`, $K_{\text{int}}^* \approx 11.46$, module
    neck holding capacity $3 K_{\text{int}}^* \approx 34.4 \gg K_{\max}(24) = 11.46$).
  - Variational simplex-CLR hub gate flow (`hubFreeEnergy_deriv_nonpos` in Lean at fixed alignment):
    $\dot{x}_m = \gamma x_m (s_m - \sum_j x_j s_j)$, $s_m = (1 - \epsilon) K_m \cos(\phi_{u_m} - \phi_0) - \tau \log x_m$
    (`γ = 0.5`, `τ = 0.30 < τ_crit ≈ 0.695` for local symmetry breaking at $r = 24, \epsilon = 0.6$).
  - Robustness gate arm: `gate_mode = "power"` ($p = 2.0 > p_{\text{crit}} \approx 1.913$).
- **Linearly-stable reciprocal causal interventions (verified negative-semidefinite Jacobian and exact `-4K` restoring rate):**
  - `rival_swap`: physically cross-wires downstream clusters $S_{r_1} \leftrightarrow S_{r_2}$ onto
    rival interfaces $u_{r_2}, u_{r_1}$ after `t_flip`, leaving hub, incumbent, bridges, and interior
    triangles untouched.
  - `rival_sign_sham`: negates ONLY the hidden 2-hop detuning signs of $S_{r_1}, S_{r_2}$ after
    `t_flip`, preserving exact `-4K` restoring stability, detuning magnitudes, and consonant/frustrated identity.
  - `no_outgoing`: suppresses ONLY hub→$u_m$ phase coupling after `t_flip` (distinguishes remote
    phase-mediated steering from an outgoing-perturbation-dependent echo).

### 2. Preregistered Panels (`Tools/wave_probing_study.py`)

This is a structured deterministic mechanism grid — NOT an i.i.d. population sample. Descriptive
cluster summaries group paired repeats (twins, local-decoy counterbalancing, and cyclic rotations)
within 12 genuinely distinct non-conjugate parent configurations (exact dynamic `df = n_parents - 1`,
zero sign-mirror duplicates verified by unit test).

- **Panel A (Primary Within-$r$ Reversal at fixed $r = 24$):**
  12 non-conjugate parents (`d_mag in {4.2, 4.8, 5.4}` $\times$ `bad_rel_sign in {-1, +1}` $\times$
  `d_prep in {0.0, 0.03}`) $\times$ 2 rival-exchange twins $\times$ 3 cyclic rotations = 72 rows.
  Run at standard prep (`T_prep = 72 = 3 τ_idle`) and extended prep (`T_prep = 240 = 10 τ_idle`),
  each followed by `T_rec = 120 = 5 τ_idle`. Arms: `eps_0.6`, `eps_0.4`, `eps_0.0`, `power_0.6`,
  `equal_share`, `frozen_bridge`, `frozen_all`, `rival_swap`, `rival_sign_sham`, `no_outgoing`.
- **Panel B (Counterbalanced Deceptive-Lure + Calm-World Opportunity Cost at fixed $r = 24$, `T_end = 120`):**
  12 non-conjugate parents (`d_mag in {4.2, 4.8, 5.4}` $\times$ `bad_rel_sign in {-1, +1}` $\times$
  `phi_off in {0.45, 0.65}`) $\times$ 2 counterbalanced `local_match in {False, True}` $\times$
  2 twins $\times$ 3 cyclic rotations = 144 rows. Lure starts strongest (`K = 6.0, x = 0.80, phi_u = 0`).
  One rival starts locally advantaged (`K = 2.0, x = 0.12, phi_u = 0`) and the other locally
  disadvantaged (`K = 1.2, x = 0.08, phi_u = phi_off`). Counterbalancing `local_match` guarantees
  EVERY $t = 0$ local shortcut (both forward and inverse!) achieves $\le 50\%$ accuracy. Includes a
  separate **Calm-World Opportunity Cost** comparator (`eps = 0.6, 0.4, 0.0` on unchanged consonant
  incumbents through `T = 120`).
- **Panel C (Capacity-Crossing Sweep across $r \in \{6, 10, 12, 14, 18, 20, 22, 24\}$ at $\epsilon = 0.6$, plus historical $r = 6, \epsilon = 0.0$):**
  24 paired rows evaluated in BOTH matched physical time (`T_prep = 240, T_rec = 120`) and matched
  dimensionless idle-decay time (`2ηT_prep/r = 10`, `2ηT_rec/r = 5`), with forced continuations
  launched from exact `times.index(t_prep)` and unresolved oracle ratios flagged as `null` when
  `mean_C_oracle < 1e-4`. Includes equal-gate calibration verifying aggregate capacity ($r > 4M = 12$).
- **Panel D (Near-Zero Recovery-Speed Crossover Calibration):**
  Single living bond starting at $K(0) = 0.05$, idle ($c = 0$) for $a = 4.0$ then aligned ($c = 1$)
  for $b = 4.0$ across $r \in \{6, 8, 10, 12, 16, 24\}$, directly verifying $K(2a) < K(0)$ for
  $r \le 8$ and $K(2a) > K(0)$ for $r > 8$.

### 3. Consistent Scoring, Sealed Continuations, and Independent Gates

- **Stability & Choice:** Sampled over 21 frames spanning the final 10 time units (`dt_frame = 0.5`,
  identical for midpoint and `DOP853`). A trajectory commits stably to branch `w` iff `w` remains
  unique maximum of $g_m K_m$ with $g_w K_w \ge 1.5 \max_{j \ne w} g_j K_j$ and $K_w > 1.0$ at all 21 frames.
- **Metrics (strictly consistent across all arms):**
  1. **Common whole-graph canonical metrics:** `C_all_trans`, `C_all_stored`, `H_bridge` (identical
     definition for every autonomous and forced arm).
  2. **Commitment-conditioned canonical capital (`C_committed`):** `canon_metrics.C` on Core + stably
     committed module (topology-aware on `rival_swap` so cross-wired edges and connected interiors
     are scored on the actual physical graph; strictly `0.0` for any unsettled / uncommitted
     trajectory or any forced continuation that fails to stably commit to its commanded branch).
  3. **Unconditioned top-branch diagnostic (`C_top_branch`):** Core + `argmax(gK)` regardless of
     stability, reported separately for transparency.
- **Independent primary gates (no aggregate pass):**
  1. `survival_above_threshold`: Rowwise per-rival check at `T_prep = 240`: 72/72 rows of `eps_0.6`
     satisfy $\min(K_{\text{good}}, K_{\text{bad}}) \ge 0.50$ AND $\min(\text{ratio}_{\text{good}}, \text{ratio}_{\text{bad}}) \ge 0.98$
     over `[220, 240]`, while `eps_0.4` and `eps_0.0` have 0/72 rows with ANY rival $\ge 0.50$.
  2. `availability`: Sealed forced continuations establish `good` strictly best (`> 1e-6`) over
     `hold`, `bad`, and `equal` on BOTH consistent `C_committed` AND consistent `C_top_branch`
     on $\ge 65/72$ Panel A (ext) rows and $\ge 130/144$ Panel B rows.
  3. `choice_reversal_ext` & `choice_deceptive_lure`: Parent-cluster LCB95 $\ge 0.70$ separately.
  4. `causal_routing_panel_a` & `causal_routing_panel_b`: `rival_swap` **stably redirects to the
     opposite rival** (`winner == bad`) with cluster LCB95 $\ge 0.70$ AND drops intact accuracy
     by LCB95 $\ge 0.15$, while `rival_sign_sham` preserves paired rowwise choice (`>= 0.90`) and
     loses `<= 10%` of intact successes (preventing symmetric sign-flip cancellation).
  5. `living_and_reserve_advantage_ext`: On Panel A (ext), `eps_0.6` beats all 6 controls (`hold_0.6`,
     `eps_0.0`, `eps_0.4`, `equal_share`, `frozen_bridge`, `frozen_all`) on paired `C_committed`
     (LCB95 $> 10^{-6}$) AND beats `hold_0.6`, `eps_0.0`, `frozen_all` on common whole-graph `C_all_trans`.
  6. `living_advantage_lure`: On Panel B, `eps_0.6` beats `hold_0.6`, `equal_share`, `frozen_bridge`,
     and `frozen_all` on `C_committed` (LCB95 $> 10^{-6}$), while honestly reporting calm/immediate
     opportunity cost vs `eps_0.0`.
  7. `recovery_speed_r8_crossover`: Panel D confirms net loss for $r \le 8$ and net gain for $r > 8$.
  8. `numerical_verified`: 0 winner flips under step halving (`dt = 0.025 -> 0.0125`) across ALL
     Panel A (ext) and Panel B arms (including all 3 causal arms!), AND 100% stable-winner match
     against adaptive `DOP853` over the identical 21-frame window with `max_K_err < 1e-2` and `max_x_err < 1e-3`.
