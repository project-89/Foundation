---
# PROJECT 89 DOCUMENT METADATA
doc_id: rung31-directional-shell-audit-001
version: 1.0.0
last_updated: 2026-12-17
status: sealed
author: Antigravity
contributors:
  - Astra (gpt-6.3-astra)

# DOCUMENT RELATIONSHIPS
parent_docs:
  - doc_id: root-index-001
    relationship: complements
child_docs: []
related_docs:
  - doc_id: repository-guidelines-001
    relationship: informs

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence_lattice
keywords: rung31, protein_folding, directional_water, crankshaft, living_lattice, clifford_clr

# SYNCHRONIZATION
last_sync: 2026-12-17
sync_notes: Sealed after dual byte-exact deterministic replays from clean Git HEAD 495dcfb74.
---

# Rung 31 Prospective Audit — Directional Water Occlusion, Concerted Crankshaft Motion & Living HB/NP Lattice

## Conceptual Story (Plain English)

### 1. What hypothesis were we testing?
Earlier folding experiments left us with three interlocking mechanical puzzles. First, our water model checked for nearby protein atoms in a full sphere around every water-loving group, so a surface group pointing safely out into open water could still get penalized for the protein body sitting behind it — making folded chains want to puff outward. Second, rotating one backbone hinge at a time acted like a long lever arm, swinging whole ends of a protein outward and causing even true folded structures to drift. Third, our living self-adjusting lattice was running on polar sites that carried almost no fold signal, while the hydrophobic contacts that actually hold a protein core together stayed locked at instant equilibrium.

In this study, we tested all three fixes together on freshly generated, strictly balanced distortions of the same three small proteins (one helical, one mixed, one beta-sheet), using zero machine learning and zero native-structure shortcuts:
- Replace the full-sphere water check with a zero-parameter **forward-facing window** that only counts protein crowding in front of where each water-loving group actually points, paired with a control that simply softens the old spherical water penalty to the same average strength (calibrated on disjoint archived geometries of those same three proteins).
- Make **local concerted crankshaft moves** (rotating short internal segments without whipping the ends) the main motion engine over a longer schedule, and separately test whether true measured folded proteins stay put under those moves.
- Remove the noisy polar-site coupling law from the main model and place the living, self-adjusting lattice on **both** the cooperative backbone hydrogen-bond network and the rotating hydrophobic contact network, alongside isolated frozen and instant-equilibrium controls for each network.

### 2. Did it pass, fail, or come back mixed?
**Mixed — zero of the strict six-cell universal gates passed, yet the controls cleanly isolated a sharp geometric contrast between side chains and the backbone, steadier measured-native structures on two of three proteins, and genuine trajectory-level activity from both living networks.**

Every single target passed all balance checks on the first try, and two independent clean runs reproduced every single output byte-for-byte. Yet the headline directional-window arm did not beat the softened spherical control on either overall refinement or overall closer-shape recognition, and already-stretched chains still tended to expand slightly rather than contract.

### 3. Mechanically, why did the system behave that way?
Our controlled breakdown points to a clear mechanistic interpretation across all three ingredients:

- **The forward window strongly helped side chains, while hurting backbone recognition.** Side chains point radially outward from the protein core toward open water. Looking only in front of side chains improved closer-to-native accuracy in five of six cells (and tied in the sixth) — turning a near-random side-chain signal into one of the strongest fold detectors in the energy function. Backbone hydrogen-bond groups behave very differently: inside helices and especially beta-sheets, they point *across the chain* toward their hydrogen-bonding partner. Because the forward window saturates much more rapidly when crowding sits straight ahead, pointing directly at a neighboring strand is associated with *higher* backbone burial whenever a hydrogen bond is not completely saturated — penalizing near-native beta-sheets and coinciding with steeper polar drops on expanding backbone moves. While this decomposition establishes a strong association rather than an isolated causal proof, it is consistent with why the beta-sheet protein was the exact target where the forward window hurt both recognition and native stability, and why simply softening the spherical penalty outperformed the uniform forward window during motion.
- **Concerted crankshaft motion curtailed outward swelling and steadied measured folds, though single-hinge moves still achieved larger pooled compaction gains.** Local crankshaft moves cut outward swelling by nearly fourfold compared to single-hinge rotations, kept true measured folds substantially steadier on the helical and mixed proteins, and kept every block-motion arm moving closer to native on both compact and stretched starts. By contrast, single-hinge forward moves achieved a larger overall pooled improvement by expanding tightly packed chains strongly while letting stretched chains drift slightly worse. Even under local crankshaft moves, on stretched chains the average energy drop from steric clash relief and backbone desolvation on accepted expanding moves was more than ten times larger than the opposing average energy rise from hydrophobic burial and shielding, so stretched chains continued drifting slightly outward instead of contracting inward.
- **Both living networks genuinely steered motion, without producing a universal accuracy win yet.** Turning on living adaptation in the backbone hydrogen-bond network changed nearly half to over four-fifths of final shapes compared with instant-equilibrium and frozen controls, and nudged average refinement slightly better than both on the pooled set. Turning on living adaptation in the hydrophobic network also changed trajectories cleanly, though on about one in six accepted moves the living lag pushed in the opposite direction of the equilibrium hydrophobic change — a leading hypothesis is that the saturation cap still responds instantaneously while the pair couplings adapt more slowly. In the primary block-motion arm, no brand-new contact ever started from complete absence and grew strong during these short local moves (all gains came from strengthening already-weak contacts, though isolated zero-to-strong hydrogen-bond crossings did occur in the single-hinge arms and the instant-equilibrium control).

### 4. What does this tell us to try next?
Two clear, testable physics directions emerge immediately from this audit:
1. **Separate outward-facing side-chain geometry from partner-facing backbone geometry (and rebalance steric/desolvation vs hydrophobic attraction).** A post-hoc check on the untouched starting shapes shows that keeping the forward window on outward-facing side chains while reverting backbone groups to an isotropic shell immediately boosts polar-only and full-score recognition above both pure models — and testing why steric/polar expansion still outweighs hydrophobic contraction by an order of magnitude is the direct path to true bidirectional folding on stretched chains.
2. **Resolve the hydrophobic cap/lag mismatch and test faster coupling-vs-geometry coupling or larger collective moves.** Coupling the saturation cap consistently with the living state (or understanding why frozen warm hydrophobic couplings resisted outward drift slightly better than adapting ones) and exploring wider collective moves that can actually bring separated hydrophobic and H-bond partners into range for the first time are the natural next controlled experiments.

---

## Technical Details & Receipts

### Provenance, Determinism & Verification

- **Clean locked Git `HEAD`:** `495dcfb741f40971bd049d1529559bc8c9d94b45` (branch `exp/rung31-multiscale-protein-folding`)
- **Pre-run source bundle SHA-256 (110 transitive files):** `ec70def0208341a85699e6316af871793284595d68a4a43107ee8cfcde05641f`
- **Disjoint calibration pool (`docs/audits/water-response/inputs.json.gz`):** SHA-256 `ccb754e53eca4e8ef5701d1ea871c54b945309172d9ef9a04909dfa2fef283cf`, `ISO_AMP_SCALE = 0.7159307648681069`
- **Fresh disjoint panel seeds:** `SEED_BASE = 89610000`, `SHUFFLE_SEED = 89619999`
- **Lean 4 companion (`Tools/DirectionalShell.lean`):** 28 theorems verified under `-DwarningAsError=true` with standard axioms only (`[propext, Classical.choice, Quot.sound]`; exact output in `axioms.txt`).
- **Dual clean replays:** `run1` and `run2` executed sequentially from clean lock `HEAD`; `diff -qr run1 run2` exited `0` (byte-identical across all 40 output files: 20 payloads and 20 `.sha256` sidecars).
- **Independent checker (`Tools/directional_study.py check docs/audits/directional-shell`):** `CHECK PASS` (`ok = true`), maximum SVD discrepancy `8.88e-16` at endpoint / `1.11e-15` across both checkpoints (`native_svd = 2.22e-16`), maximum shape discrepancy `6.66e-16` at endpoint / `8.88e-16` across both checkpoints, `0.0` on all move counts and `moves_mid`, maximum cross-score discrepancy `4.62e-14`.
- **SciPy 64-sweep verifier (`results.json` `errors`):** `np_cap_id = 8.44e-15`, `step_hb_lag = 2.80e-11`, `step_np_lag = 7.36e-13`, `rebuild_b_fwd = 0.00e+00`, `rebuild_hbc = 0.00e+00`, `rebuild_npc = 0.00e+00`, `hits_I_rebuild = 0.00e+00`, `degenerate_proposals = 0` across all 12 arms × 72 near cases.
- **Panel recognition eligibility:** **6/6 strata confirmatory-eligible on pass 1** (`1VII`, `1CRN`, `1PGB` all `ok = True`, `second_pass = False`, all compact/extended/pooled balance gates passed).

### Preregistered Shared Gates (6 Target × Stratum Cells)

| Gate | Pass Count | Shared Verdict |
|---|---:|---|
| `gate_A_directional` | `0/6` | `FAIL` |
| `gate_A_dynamic` | `2/6` | `FAIL` |
| `gate_A_dynamic_iso_sel` | `1/6` | `FAIL` |
| `gate_A_neutral` | `2/6` | `FAIL` |
| `gate_B_directional` | `1/6` | `FAIL` |
| `gate_B_restoration` | `0/6` | `FAIL` |
| `gate_C_motion` | `2/6` | `FAIL` |
| `gate_C_motion_and_native` | `1/6` | `FAIL` |
| `gate_C_native` | `4/6` | `FAIL` |
| `gate_C_native_mid` | `2/6` | `FAIL` |
| `gate_D_recognition_common` | `1/6` | `FAIL` |
| `gate_D_recognition_own` | `1/6` | `FAIL` |
| `gate_E_hb_recognition_common` | `0/6` | `FAIL` |
| `gate_E_hb_recognition_own` | `0/6` | `FAIL` |
| `gate_E_hb_refinement` | `0/6` | `FAIL` |
| `gate_E_np_recognition_common` | `0/6` | `FAIL` |
| `gate_E_np_recognition_own` | `0/6` | `FAIL` |
| `gate_E_np_refinement` | `1/6` | `FAIL` |

### Neutral Static Prepack Decomposition (Pooled All 72 Pairs)

| Neutral Readout | Accuracy | Mean Gap (Far − Near) | Median Gap |
|---|---:|---:|---:|
| Forward polar only | `38/72` (`52.8%`) | `+0.4402` | `+0.2553` |
| Isotropic polar only | `38/72` (`52.8%`) | `+0.2803` | `+0.4792` |
| Scaled isotropic polar only | `38/72` (`52.8%`) | `+0.2007` | `+0.3431` |
| Squared-cone polar only | `37/72` (`51.4%`) | `+0.2830` | `+0.0734` |
| Hemisphere polar only | `36/72` (`50.0%`) | `+0.3034` | `+0.1096` |
| Reversed-ray polar only | `33/72` (`45.8%`) | `+0.1813` | `-0.3050` |
| Forward backbone polar only | `29/72` (`40.3%`) | `-0.4187` | `-0.7147` |
| Isotropic backbone polar only | `38/72` (`52.8%`) | `+0.2613` | `+0.4641` |
| Forward side-chain polar only | `50/72` (`69.4%`) | `+0.8589` | `+0.8368` |
| Isotropic side-chain polar only | `33/72` (`45.8%`) | `+0.0191` | `-0.0844` |
| Full neutral `F_common` (forward) | `49/72` (`68.1%`) | `+5.2087` | `+3.5203` |
| Full neutral `F_iso_common` | `48/72` (`66.7%`) | `+5.0489` | `+3.9417` |
| Full neutral `F_iso_amp_common` | `49/72` (`68.1%`) | `+4.9692` | `+3.6316` |
| Full neutral cone | `48/72` (`66.7%`) | `+5.0515` | `+2.8636` |
| Full neutral hemisphere | `47/72` (`65.3%`) | `+5.0719` | `+2.9431` |
| Full neutral reversed-ray | `49/72` (`68.1%`) | `+4.9498` | `+5.2710` |
| Full neutral historical (`iso` + `V_sat`) | `48/72` (`66.7%`) | `+4.8900` | `+3.8177` |
| Full neutral (`fwd` + `V_sat`) | `47/72` (`65.3%`) | `+5.0499` | `+3.6147` |

> **Exploratory post-hoc counterfactual (not preregistered):** Combining isotropic backbone polar burial with forward-hemisphere side-chain polar burial on these identical 72 neutral prepacks yields polar-only accuracy `43/72` (`59.7%`, mean gap `+1.1201`) and full neutral accuracy `51/72` (`70.8%`, mean gap `+5.8887`). This is strictly a post-hoc mechanistic clue for a future prospective protocol, not a confirmatory gate.

### All 12 Arms — Pooled End (Sweep 64 / 8 Moves) & Midpoint (Sweep 32 / 4 Moves)

| Arm | All ΔRMSD (avg3) | Cmp ΔRMSD | Ext ΔRMSD | All ΔD_s | All ΔR_g | `F_common` | `F_iso` | `F_own` | Mid ΔRMSD / `F_common` | In / Out Moves |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **1. Primary (`block_fwd_hb_live_np_live`)** | `-0.0132` (`-0.0114`) | `-0.0155` | `-0.0108` | `-0.0168` | `+0.0229` | `49/72` (`68.1%`) | `51/72` | `49/72` | `-0.0081` / `50/72` | `320/255` |
| 2. Directional ctrl (`block_iso_hb_live_np_live`) | `-0.0129` (`-0.0112`) | `-0.0127` | `-0.0131` | `-0.0177` | `+0.0316` | `53/72` (`73.6%`) | `51/72` | `51/72` | `-0.0112` / `52/72` | `326/248` |
| 3. Amplitude ctrl (`block_iso_amp_hb_live_np_live`) | `-0.0140` (`-0.0129`) | `-0.0097` | `-0.0183` | `-0.0180` | `+0.0261` | `51/72` (`70.8%`) | `50/72` | `50/72` | `-0.0108` / `50/72` | `314/259` |
| 4. Motion ctrl (`single_fwd_hb_live_np_live`) | `-0.0184` (`-0.0166`) | `-0.0397` | `+0.0029` | `-0.0321` | `+0.0837` | `51/72` (`70.8%`) | `53/72` | `51/72` | `-0.0166` / `46/72` | `302/274` |
| 5. Shell x motion (`single_iso_hb_live_np_live`) | `-0.0292` (`-0.0230`) | `-0.0466` | `-0.0118` | `-0.0451` | `+0.0986` | `49/72` (`68.1%`) | `48/72` | `49/72` | `-0.0144` / `47/72` | `316/259` |
| 6. HB zero-lag (`block_fwd_hb_eq_np_live`) | `-0.0120` (`-0.0088`) | `-0.0141` | `-0.0098` | `-0.0154` | `+0.0229` | `48/72` (`66.7%`) | `50/72` | `48/72` | `-0.0064` / `50/72` | `317/257` |
| 7. HB frozen warm (`block_fwd_hb_fixed_np_live`) | `-0.0128` (`-0.0085`) | `-0.0126` | `-0.0130` | `-0.0167` | `+0.0264` | `50/72` (`69.4%`) | `48/72` | `50/72` | `-0.0084` / `50/72` | `323/252` |
| 8. NP zero-lag (`block_fwd_hb_live_np_eq`) | `-0.0126` (`-0.0107`) | `-0.0148` | `-0.0103` | `-0.0162` | `+0.0236` | `49/72` (`68.1%`) | `50/72` | `49/72` | `-0.0087` / `50/72` | `318/257` |
| 9. NP frozen warm (`block_fwd_hb_live_np_fixed`) | `-0.0144` (`-0.0127`) | `-0.0180` | `-0.0108` | `-0.0172` | `+0.0187` | `49/72` (`68.1%`) | `49/72` | `49/72` | `-0.0105` / `50/72` | `319/256` |
| 10. HB ablation (`block_fwd_hb_held_np_live`) | `-0.0084` (`-0.0075`) | `-0.0081` | `-0.0086` | `-0.0131` | `+0.0319` | `51/72` (`70.8%`) | `51/72` | `46/72` | `-0.0078` / `50/72` | `307/269` |
| 11. Bridge no-site (`block_iso_hb_live_np_eq`) | `-0.0120` (`-0.0121`) | `-0.0115` | `-0.0125` | `-0.0169` | `+0.0327` | `51/72` (`70.8%`) | `50/72` | `51/72` | `-0.0102` / `51/72` | `319/255` |
| 12. Bridge Arm 14 (`block_iso_hb_live_np_eq_sat_site`) | `-0.0127` (`-0.0116`) | `-0.0138` | `-0.0115` | `-0.0176` | `+0.0316` | `52/72` (`72.2%`) | `51/72` | `51/72` | `-0.0102` / `51/72` | `320/255` |

### Primary Arm 1 (`block_fwd_hb_live_np_live`) — Per-Cell Breakdown

| Cell | ΔRMSD (closer) | ΔD_s (closer) | ΔR_g (med) | Δ\|R_g−R_0\| | `F_common` (gap) | Gate A (N/D) | Gate B (Dir/Str) | Gate C (Mot/Nat) | Gate D (Com) | Gate E (HB/NP Ref) |
|---|---:|---:|---:|---:|---:|---|---|---|---|---|
| `1VII` compact | `-0.0094` (`7/12`) | `-0.0106` (`7/12`) | `+0.0221` (med `-0.0007`) | `-0.0221` | `8/12` (`+4.48`) | `F/P` | `F/F` | `F/P` | `F` | `F/P` |
| `1VII` extended | `-0.0124` (`9/12`) | `-0.0152` (`8/12`) | `+0.0119` (med `+0.0187`) | `+0.0119` | `8/12` (`+5.74`) | `P/F` | `F/F` | `F/P` | `F` | `F/F` |
| `1CRN` compact | `-0.0045` (`6/12`) | `-0.0064` (`6/12`) | `+0.0249` (med `+0.0361`) | `-0.0249` | `10/12` (`+3.40`) | `F/P` | `F/F` | `F/P` | `P` | `F/F` |
| `1CRN` extended | `-0.0127` (`10/12`) | `-0.0201` (`10/12`) | `+0.0314` (med `+0.0351`) | `+0.0314` | `11/12` (`+9.68`) | `P/F` | `F/F` | `P/P` | `F` | `F/F` |
| `1PGB` compact | `-0.0326` (`10/12`) | `-0.0344` (`11/12`) | `+0.0194` (med `+0.0182`) | `-0.0194` | `6/12` (`+9.38`) | `F/F` | `P/F` | `F/F` | `F` | `F/F` |
| `1PGB` extended | `-0.0075` (`7/12`) | `-0.0138` (`7/12`) | `+0.0275` (med `+0.0150`) | `+0.0275` | `6/12` (`-1.00`) | `F/F` | `F/F` | `P/F` | `F` | `F/F` |

### Fixed-Endpoint Cross-Scores & Selector Sensitivities on Arm 1 (Pooled 72 Pairs)

- `F_common` (fwd, `starts_common`): `49/72` (`68.1%`, gap `+5.2802`)
- `F_iso_common` (iso, `starts_common`): `51/72` (`70.8%`, gap `+5.1411`)
- `F_iso_amp_common` (iso × `0.716`, `starts_common`): `51/72` (`70.8%`, gap `+5.1123`)
- `F_cone_common`: `50/72` (`69.4%`, gap `+5.2276`)
- `F_hemi_common`: `51/72` (`70.8%`, gap `+5.2536`)
- `F_rev_common`: `49/72` (`68.1%`, gap `+4.9559`)
- `F_site_sat` (historical `iso` + `V_sat`): `49/72` (`68.1%`, gap `+4.9503`)
- `F_fwd_site_sat` (`fwd` + `V_sat`): `49/72` (`68.1%`, gap `+5.0894`)
- Isotropic-selector sensitivity (`starts_iso` scored by `F_iso_common` / `F_common`): `52/72` (`72.2%`) / `50/72` (`69.4%`)

### Paired Refinement Contrasts & Trajectory Divergence (Pooled All 72 Near Cases)

| Contrast | ΔRMSD (sel) | ΔRMSD (avg3) | ΔD_s (sel) | ΔD_s (avg3) | Distinct Endpoints | Diverged Paths |
|---|---:|---:|---:|---:|---:|---:|
| Arm 1 vs Arm 2 (`iso`) | `-0.0003` | `-0.0002` | `+0.0010` | `+0.0005` | `70/72` | `70/72` |
| Arm 1 vs Arm 3 (`iso_amp`) | `+0.0008` | `+0.0015` | `+0.0012` | `+0.0022` | `69/72` | `69/72` |
| Arm 1 vs Arm 4 (`single_fwd`) | `+0.0053` | `+0.0052` | `+0.0153` | `+0.0143` | `72/72` | — |
| Arm 1 vs Arm 6 (`hb_eq`) | `-0.0012` | `-0.0026` | `-0.0013` | `-0.0027` | `35/72` | `35/72` |
| Arm 1 vs Arm 7 (`hb_fixed`) | `-0.0004` | `-0.0029` | `-0.0000` | `-0.0029` | `61/72` | `61/72` |
| Arm 1 vs Arm 8 (`np_eq`) | `-0.0006` | `-0.0006` | `-0.0006` | `-0.0006` | `11/72` | `11/72` |
| Arm 1 vs Arm 9 (`np_fixed`) | `+0.0012` | `+0.0013` | `+0.0005` | `+0.0005` | `40/72` | `40/72` |
| Arm 1 vs Arm 10 (`hb_held`) | `-0.0048` | `-0.0039` | `-0.0037` | `-0.0028` | `71/72` | `71/72` |
| Arm 11 vs Arm 12 (no-site vs `V_sat`) | `+0.0007` | `-0.0005` | `+0.0007` | `-0.0008` | `23/72` | — |

- **2×2 Shell × Motion Interaction `(Arm 1 − Arm 2) − (Arm 4 − Arm 5)`:** `ΔRMSD = -0.0111 A`, `ΔD_s = -0.0121 A`.
- **Paired recognition win/loss (`gains / losses / net`) on pooled 72 pairs:**
  - Arm 1 vs Neutral `F_common`: `+4 / -4` (net `+0`)
  - Arm 1 vs Arm 2 (`iso`) `F_common`: `+1 / -5` (net `-4`)
  - Arm 1 vs Arm 3 (`iso_amp`) `F_common`: `+2 / -4` (net `-2`)
  - Neutral polar `fwd` vs `iso`: `+10 / -10` (net `+0`)
  - Neutral polar `fwd` vs `rev`: `+16 / -11` (net `+5`)

### Living HB & Phase-Resolved NP Lattice Diagnostics (Pooled 72 Near Cases)

| Arm | HB Sup (`0 -> end`) | HB Pers (`K_end`) | HB Rec Weak (`K_ent -> K_end`) | HB Rec Zero (`prop0`) | NP Sup (`0 -> end`) | NP Pers (`K_end`) | NP Rec Weak (`K_ent -> K_end`) | NP Rec Zero (`prop0`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1. Primary (`hb_live`, `np_live`) | `904 -> 943` | `893` (`1.847`) | `50` (`0.311` -> `0.775`) | `0` (`0`) | `4472 -> 4474` | `4220` (`1.325`) | `254` (`0.458` -> `0.502`) | `0` (`0`) |
| 6. `hb_eq`, `np_live` | `904 -> 934` | `890` (`1.849`) | `43` (`0.891` -> `1.412`) | `1` (`2`) | `4472 -> 4473` | `4221` (`1.327`) | `252` (`0.461` -> `0.510`) | `0` (`0`) |
| 7. `hb_fixed`, `np_live` | `904 -> 978` | `898` (`1.784`) | `80` (`0.732` -> `0.732`) | `0` (`0`) | `4472 -> 4461` | `4232` (`1.322`) | `229` (`0.486` -> `0.502`) | `0` (`0`) |
| 8. `hb_live`, `np_eq` | `904 -> 947` | `893` (`1.847`) | `54` (`0.309` -> `0.760`) | `0` (`0`) | `4472 -> 4466` | `4211` (`1.314`) | `255` (`0.436` -> `0.637`) | `0` (`0`) |
| 9. `hb_live`, `np_fixed` | `904 -> 939` | `895` (`1.845`) | `44` (`0.328` -> `0.777`) | `0` (`0`) | `4472 -> 4495` | `4243` (`1.468`) | `252` (`0.917` -> `0.917`) | `0` (`0`) |
| 4. `single_fwd` (`hb_live`, `np_live`) | `904 -> 944` | `896` (`1.830`) | `42` (`0.333` -> `0.992`) | `6` (`36`) | `4472 -> 4353` | `4000` (`1.333`) | `353` (`0.432` -> `0.617`) | `0` (`0`) |

- **Backbone H-bond / polar-credit overlap on Arm 1:** total cooperative HB reward `2176.2`; marginal backbone–backbone polar credit lost when omitting heavy-atom BB–BB hits `2374.2` (forward) vs `1840.8` (isotropic).
- **Net living NP vs equilibrium NP opposition (`np_opposes_eq`):** on Arm 1, `45/288` (`15.6%`) of compact accepted moves and `49/287` (`17.1%`) of extended accepted moves had net living NP change (`d_np_cap + d_np_lin`) opposite in sign to equilibrium `d_shielded`.
- **Extended-stratum expanding-move energy budget (`mean_terms_expanding`):**
  - Arm 1 (`block_fwd`, `177` expanding vs `110` contracting): `d_clash = -0.379`, `d_polar_bb = -0.421`, `d_polar_sc = -0.009`, `d_hb = -0.272`, vs opposing `d_burial = +0.030`, `d_np_live = +0.020`.
  - Arm 2 (`block_iso`, `196` expanding): `d_polar_bb = -0.335`, `d_polar_sc = -0.052`.
  - Arm 3 (`block_iso_amp`, `189` expanding): `d_polar_bb = -0.238`, `d_polar_sc = -0.031`.

### Post-Seal Measured Native-Fold Stability Diagnostic (`native.json`)

- **Gate C Native Verdict (Arm 1 < Arm 4 on selected RMSD drift AND `|ΔR_g|` at sweep 64):** `1VII = True`, `1CRN = True`, `1PGB = False` (all 3 pass = `False`; identical pattern on 3-start averages and isotropic-selected starts).

| Target | Arm | Mid Drift (Å) | Mid ΔR_g (Å) | End Drift (Å) | End Avg3 Drift (Å) | End ΔR_g (Å) |
|---|---|---:|---:|---:|---:|---:|
| `1VII` | 1. `block_fwd` (Primary) | `0.0726` | `+0.0105` | `0.1127` | `0.1127` | `+0.0153` |
| `1VII` | 2. `block_iso` | `0.0817` | `+0.0067` | `0.1625` | `0.1494` | `+0.0282` |
| `1VII` | 3. `block_iso_amp` | `0.0817` | `+0.0067` | `0.1656` | `0.1503` | `+0.0155` |
| `1VII` | 4. `single_fwd` | `0.2320` | `+0.0100` | `0.3344` | `0.3344` | `+0.0250` |
| `1VII` | 5. `single_iso` | `0.3837` | `+0.1458` | `0.5200` | `0.5403` | `+0.2228` |
| `1VII` | 10. `block_fwd_hb_held` | `0.0683` | `+0.0051` | `0.1186` | `0.1111` | `+0.0241` |
| `1VII` | 12. `block_iso_sat_site` | `0.0817` | `+0.0067` | `0.1625` | `0.1494` | `+0.0282` |
| `1CRN` | 1. `block_fwd` (Primary) | `0.0703` | `+0.0161` | `0.1568` | `0.1568` | `+0.0241` |
| `1CRN` | 2. `block_iso` | `0.1144` | `-0.0080` | `0.1846` | `0.1846` | `-0.0017` |
| `1CRN` | 3. `block_iso_amp` | `0.0584` | `+0.0047` | `0.1666` | `0.1548` | `-0.0188` |
| `1CRN` | 4. `single_fwd` | `0.2010` | `-0.0274` | `0.2131` | `0.2131` | `-0.0425` |
| `1CRN` | 5. `single_iso` | `0.1552` | `-0.0279` | `0.2163` | `0.2163` | `-0.0704` |
| `1CRN` | 10. `block_fwd_hb_held` | `0.1299` | `-0.0199` | `0.2262` | `0.2262` | `-0.0523` |
| `1CRN` | 12. `block_iso_sat_site` | `0.0498` | `+0.0069` | `0.1205` | `0.1205` | `-0.0199` |
| `1PGB` | 1. `block_fwd` (Primary) | `0.1043` | `+0.0058` | `0.1657` | `0.1657` | `+0.0254` |
| `1PGB` | 2. `block_iso` | `0.0927` | `+0.0216` | `0.1261` | `0.1098` | `+0.0238` |
| `1PGB` | 3. `block_iso_amp` | `0.0969` | `+0.0098` | `0.1087` | `0.1130` | `+0.0073` |
| `1PGB` | 4. `single_fwd` | `0.0945` | `-0.0055` | `0.1561` | `0.1561` | `+0.0221` |
| `1PGB` | 5. `single_iso` | `0.2125` | `+0.0328` | `0.2208` | `0.1792` | `+0.0339` |
| `1PGB` | 10. `block_fwd_hb_held` | `0.0925` | `+0.0103` | `0.1560` | `0.1560` | `+0.0147` |
| `1PGB` | 12. `block_iso_sat_site` | `0.0897` | `+0.0033` | `0.1023` | `0.1130` | `+0.0203` |

### Sealed Artifact SHA-256 Manifest

| File | Bytes | SHA-256 |
|---|---:|---|
| `1crn.json.gz` | `17,396,552` | `b52d749434b9dd0357b2b9249e3f0c579d88a92903417177e4313652cf2d43ce` |
| `1pgb.json.gz` | `11,809,180` | `c96ab3d940a009a65345501a3e29d4ad1d19ef2d59470f587d18d98f444efc9c` |
| `1vii.json.gz` | `13,922,182` | `e52cfc13c4f87f099631a914ac0abb3d1ef8cd4810fa25bf0cd92d4a4892f02f` |
| `PRIOR_ART.md` | `6,237` | `00923ce5d68cbd9f5cc26a283eb254d75514deb9f3e542758a9220183bdbe0df` |
| `axioms.txt` | `2,719` | `0527fd7c8c8531667866b594bbea1cd6b51cc2e9595858090e2cc76080ff0094` |
| `choices.json.gz` | `4,045` | `feb2ea02cb958967990fa0a235e119cec79e62b7c851d7bc0dfc17d9359af285` |
| `graded.json.gz` | `5,443,081` | `cf369e50fe9bc942d05a93484455b989f31335b2c46cd2904d3e7e191b232bff` |
| `inputs.json.gz` | `745,812` | `7622b91fa71830c92338d22a477448a0aa34f7e782fe535fdb25922de5aefcf9` |
| `labels.json.gz` | `24,920` | `5910e058a3d0d6ef6105bd66c2974d56b528478e79dcea26aa26bf46bd249613` |
| `native.json` | `479,616` | `40fe49dc30f9638efd0f020a3af6560ea17f3b37038b24780877775fd3e6e246` |
| `native_trajectories.json.gz` | `9,148,483` | `56f0acdade0e59c4e1f921555f47abf378e426327ea7ce02f613fcbd41890d49` |
| `protocol.md` | `16,856` | `391cba65fcf4fb35edb9e132347a68b8b8da0b3aa24f29d211e4b62c9322d031` |
| `results.json` | `2,633,289` | `79a8b47e038784373cd9a629469366744af5cd368a4b27aac8f3fe0cf542a0c7` |
| `source.json` | `12,226` | `d309581f8223e8e3135dc16d18b3b93598a610db8f5a0fc8bb825803e4909d4e` |
| `trajectories-0.json.gz` | `60,182,218` | `e4553b4cd44fb2f1ba8a455986f76a4b47adf0d849aea58bbd7556ba9c8c54f6` |
| `trajectories-1.json.gz` | `61,722,540` | `11ae5ea19a35cea6186c7667362d5685d04987b7c8e358ed49865bdb63dd70b0` |
| `trajectories-2.json.gz` | `54,931,679` | `9361a4079f3366d9b4f88c04ca162e296f4a4787d9a7e9a0151f1b2ca49fb48a` |
| `trajectories-3.json.gz` | `56,601,050` | `217727c4954b2d733b9a6f4d7772965b57f8180abdb8d580d3a22ae46b6519d4` |
| `trajectories-4.json.gz` | `57,520,374` | `9b8250ca88ce2666d3e6d827b42cdb6708cb2ed72be85167a87ada90880b49f2` |
| `trajectories-5.json.gz` | `55,935,833` | `c68d3203ad3c933ef2d3d7adfd4ebb9c35aaf276357136410d5e4b25ed995f76` |
| `trajectories-6.json.gz` | `57,570,266` | `096b2cc8b2450e7c28b76406b9b47fab63c278f54c52d927544d86464d381e80` |
| `trajectories-7.json.gz` | `61,679,765` | `6471148c187b9eae0cede7ccfaebb9287597e4c9a8641bcbfd097f7c84d7e023` |
| `verification.json` | `6,500` | `c8231b7259e74be3967e7af9d3f83fbb3532bbefad4382e6a32c1559b290dec5` |
