---
doc_id: foundation-prospective-capacity-laws-001
version: 1.0.0
last_updated: 2026-12-17
status: verified-local
author: Gemini 4 Neon
contributors: [Astra]
parent_docs:
  - doc_id: foundation-viable-alternatives-laws-001
    relationship: generalizes
child_docs: []
related_docs:
  - doc_id: foundation-prospective-capacity-protocol-001
    relationship: underpins
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordCLR, prospective capacity, death line, whisper probes, variational simplex]
last_sync: 2026-12-17
sync_notes: Local Mode B Lean proof handoff. Shared registry unchanged.
---

# How richly connected must a living lattice be to hold several futures open at once?

Our earlier proofs showed that in a sparse neighborhood, an idle bond weakens more than twice
as fast as an active bond can rebuild, and dividing a single contact between two rivals forces
their combined strength to fade unless external power is supplied.

Here we generalize both theorems to any neighborhood richness and any number of competing
pathways, proving two sharp physical thresholds. First, active rebuilding near small coupling
can outpace idle decay if and only if neighborhood coordination exceeds eight. Second, a hub
sharing a static unit contact budget across several competing pathways admits simultaneous
positive resting couplings with zero external power if and only if coordination strictly exceeds
four times the number of pathways. Above that threshold, the hub can hold one dominant resting
bridge alongside arbitrarily lightweight, self-sustaining probe equilibria — and at fixed
alignments a single variational energy law governs both bond learning and contact sharing cleanly.

## Technical Details & Receipts

### Local Mode B Proof Handoff

File: [ProspectiveCapacity.lean](../../../Tools/ProspectiveCapacity.lean)  
Namespace: `ProspectiveCapacity`  
Branch: `exp/rung31-multiscale-protein-folding` (local only; shared registry unchanged)  
Upstream Foundation dependencies: `Foundation.Rung0_Substrate.SettledLattice` (`R0_lt_half`,
`four_div_lt_clrCostSlope`, `four_div_lt_of_rest`, `clrDrift_eq_zero_iff`,
`clr_resting_existsUnique_iff`), `Foundation.Rung0_Substrate.JointCoherenceConvergenceUC`
(`tendsto_ratio_zero`), and `Foundation.Rung0_Substrate.JointCoherenceAscent` (`clrCost`,
`clrCostSlope`, `clrDrift_eq_mobility_form`).

#### 1. General Recovery-Speed Asymmetry (`r = 8` sharp threshold)

- `idle_log_rate`: At $c = 0$, $\dot{K}/K = -2\eta/r$.
- `active_log_rate_lt`: For $\eta > 0, K > 0, c \le 1$, $\dot{K}/K < \eta(1/2 - 2/r)$.
- `recovery_budget_general`: Over idle duration $a \ge 0$ followed by active duration $\le b$
  ($r \ge 4$), $K(T) \le K(0)\exp(-(2\eta/r)a + \eta(1/2 - 2/r)b)$. Specializing $\eta = 1/2, r = 6$
  recovers `InactiveLinkBudget.budget` (`-a/6 + b/12`).
- `strict_loss_within_ratio`: For $a > 0, r > 4$, and $(r - 4)(T - a) \le 4a$, strictly $K(T) < K(0)$.
- `growth_bound_beats_decay_iff`: $2\eta/r < \eta(1/2 - 2/r) \iff r > 8$.
- `active_growth_beats_idle_near_zero`: Sharp converse — for $\eta > 0, r > 0$, and $c > 8/r$
  (in particular $c = 1$ with $r > 8$), there exists $\delta > 0$ such that for all $k \in (0, \delta)$,
  instantaneous active log-growth strictly exceeds idle log-decay rate $2\eta/r$.

#### 2. Multi-Pathway Prospective Capacity Law (`4M < B * r`; unit budget `M < r/4`)

- `shared_response_fin` & `shared_log_product_rate_lt`: For $M \ge 1$ funded positive links sharing
  budget $\sum_{i=1}^M g_i \le B$ ($B > 0$, $0 \le g_i$, $c_i \le g_i$),
  $\sum_i \dot{K}_i/K_i < \eta(B/2 - 2M/r) + \sum_i P_i/(2 E_i)$ where $E_i = b_i K_i^2 / r$.
- `shared_product_endpoint` & `shared_product_unfunded`: Integrating over $(0, T)$ yields
  $\prod_i K_i(T) < (\prod_i K_i(0)) \exp(\eta(B/2 - 2M/r) T)$ when unfunded. Specializing
  $M = 2, B = 1, \eta = 1/2, r = 6$ recovers `SharedContact.unfunded` (`exp(-T/12)`).
- `shared_product_strict_decay_below_capacity`: Whenever $B r \le 4M$, $\prod_i K_i(T) < \prod_i K_i(0)$
  strictly for every $T > 0$.
- `shared_required_draw`: Maintaining storage floor $E_i \ge f > 0$ without product loss requires
  total external work $W(T) - W(0) > 2\eta f (2M/r - B/2) T$ (generalizing `SharedContact.required_draw`).
- `simultaneous_equilibria_iff`: Sharp two-sided threshold — $M \ge 1$ branches sharing static
  budget $B > 0$ admit simultaneous strictly positive unfunded CLR resting couplings $K_i^* > 0$
  **if and only if** $4M < B r$ (for unit budget $B = 1$: $r > 4M$).

#### 3. Dominant Bridge + Whisper-Quiet Self-Sustaining Probes (`r > 4M`)

- `whisper_probe_exists`: For any $r > 0$, probe share cap $B_p > 4/r$, and coupling cap $\varepsilon > 0$,
  there exist $c_p \in (4/r, B_p)$ and $K_p \in (0, \varepsilon)$ with `clrDrift η r c_p K_p = 0`.
- `dominant_window_nonempty_iff`: $(4/r, 1 - 4(M-1)/r)$ is nonempty iff $4M < r$.
- `dominant_plus_whisper_probes`: For $M \ge 2$, any dominant share $c_{\text{dom}} \in (4/r, 1 - 4(M-1)/r)$,
  and any $\varepsilon > 0$, a hub admits a positive resting equilibrium $K_{\text{dom}}^* > 0$ and
  $M - 1$ strictly positive self-sustaining probe equilibria $0 < K_{\text{probe}}^* < \varepsilon$
  strictly inside unit total budget with zero external standby power (note: choosing $\varepsilon \le K_{\text{dom}}^*$
  ensures $K_{\text{probe}}^* < K_{\text{dom}}^*$).

#### 4. Variational Simplex-CLR Hub Gate Flow

- `hubGate_sum_eq_one`: $g_i = \epsilon/M + (1 - \epsilon)x_i$ conserves $\sum_i g_i = 1$ on the simplex.
- `replicator_sum_zero` & `replicator_inner_eq_var`: Replicator drift conserves $\sum_i x_i = 1$ and
  its score inner product equals $\gamma \sum_i x_i (s_i - \bar{s})^2 \ge 0$.
- `hubFreeEnergy_deriv_nonpos`: Exact variational descent identity for
  $F(K, x) = \sum_i [U_r(K_i) - g_i K_i c_i] + \tau \sum_i x_i \log x_i$ at fixed alignments $c$:
  $$\dot{F} = -\sum_i \eta R_0(K_i)(U_r'(K_i) - g_i c_i)^2 - \gamma \sum_i x_i (s_i - \bar{s})^2 \le 0.$$

### Scope Limits & Verification

These continuous-time theorems do not certify finite-step integrators, phase-wave propagation,
detuned locking limits, or whole-graph `canon_metrics.C` utility; those are tested empirically in
the companion study.

- Command: `lake env lean -DwarningAsError=true Tools/ProspectiveCapacity.lean` — exited 0, zero warnings.
- All 20 headline theorems in [axioms.txt](axioms.txt) (plus all 4 helper lemmas `window_log_mvt`,
  `idle_log_change`, `active_log_change_lt`, `funded_log_rate` — 24 theorems total) depend ONLY on
  `[propext, Classical.choice, Quot.sound]`.
- Source SHA-256 (`Tools/ProspectiveCapacity.lean`): `54651ea1c8c8b38c8f1b03c6432e372c10b95acda7f3f0a4c2b64a455e08d940`
- Axioms SHA-256 (`docs/audits/prospective-capacity/axioms.txt`): `04db496851a3969e910438e2ab548127109a0bcc945eabc34b16cb7f605a5d98`
