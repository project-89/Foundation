# Skyrmion native substrate v2 — independent software review

Verdict: **PASS**

## Bound object

- Work: `lmw2-e37353fe0c6da83c3bb87e36234ac5af`
- WorkSpec: `1f16fad7530260d4ec3f708977679b44f5f66f83a5eeada3253881c2f7eea8a9`
- Candidate: `a27e7924433969cfe2dc97e71b043b9a21290e92ecf6a556c23559146a9ebc0d`
- Candidate commit/tree: `dcb235f7f40340b41ff5ae04d8b6750a11da93dc` / `5aee2b7d00a5463845a700fd5633d471b5a76f7e`
- Producer custody closure: `e32f17f82c6bd3c539522ac6f59d6c28230b8462`
- Specification: `experiments/lm_core/protocols/SKYRMION_NATIVE_SUBSTRATE_V2.md`, SHA-256 `2883b8a2eb131c82a47eb2aec27df64f1e4b28a098a82c9c340fc7dfecbb2fe1`, 48,840 bytes, 656 newline-counted lines.

The conversational description called this a 655-line specification. The exact sealed file has 656 lines; no WorkSpec field or focused command binds an exact line count, so this is not a contract defect.

## Independent audit

The Candidate is structurally exact. Its candidate commit adds only `CHECK_SKYRMION_NATIVE_SUBSTRATE_V2.operational.json`; the receipt is 2,338 bytes at SHA-256 `3e86c9c75ad27a3a33c6ff485fe560ea1499ee83db4f2882132a313bcc328947`, records the registered command and environment exactly, exits zero, has empty stderr, and binds the already-committed specification bytes. Candidate publication and producer handoff add only their respective immutable work object and event.

The specification contains all twelve required sections and materially implements them rather than merely naming them: seven-layer device architecture; calibrated drive/sensing contracts; LLG, Thiele, phase-amplitude, current, and grounded-relaxation mappings; typed commands and a fail-safe state machine; progressive T0–T4 builds; protocol common core; calibration rules; tier-specific acceptance/falsification gates; immutable receipt schema; safety and device-abort rules; cost/facility tiers; partner/home boundaries; theorem-to-measurement obligations; failure pivots; and an executable first queue.

The two legacy source identities were recomputed from extant repository copies and match the declared custody exactly:

- `papers/roadmap/skrmion_hardware.md`: `b2d6ea24250d6ed17e49b90087a4b611127db2f9757970cba7e83c70eaf7c5c7`, 37,231 bytes.
- `papers/roadmap/skyrmion_overview.md`: `3b522ef6451f1d5377ffac2c8f517a1bb6dea0b2201ae10928ffca904513ff8e`, 19,741 bytes.

Their numerical claims are explicitly demoted to planning priors until bound to a named stack, geometry, operating conditions, calibration, and primary source or receipt.

## Hostile boundary checks

1. **No exact-Lohe laundering.** LLG is the primary plant model; Thiele is conditional on controlled collective-coordinate closure; Lohe-type language is permitted only after stable normalized coordinates, reduced closure, and held-out directed-transport identification. Failure routes the work back to field/reduced mechanics.
2. **No fixed-reservoir learning laundering.** T3 freezes the physical reservoir and may earn only `FIXED_RESERVOIR`. Error-dependent, persistent physical change, held-out B improvement, protected-A equivalence, restart survival, and hostile controls are reserved for T4.
3. **No topology laundering.** Bubbles, Hall anomalies, circular images, PAS, and persistent-homology summaries are explicitly insufficient for skyrmion identity, causal coupling, retention, or Nursery credit.
4. **No device/performance/energy/density credit.** The document is labeled a registered engineering draft and planning artifact. Energy requires calibrated device-plane and wall-plug boundaries; density requires an addressable cell plus routing, thermal, redundancy, and yield accounting. Budget bands are planning estimates, not procurement facts.
5. **Executable falsification.** T0 rejects acquisition and analysis artifacts; T1 separates state identity from ordinary domains and drift; T2 intervenes on coupling and competes with shared-drive/generic models; T3 uses leakage-safe sealed cohorts and causal ablation; T4 excludes digital-head fitting, heat, drift, transient change, and checkpoint restoration.
6. **Safety and facility boundary.** Home work is limited to analysis and enclosed low-power surrogate instrumentation. High-power RF, high voltage, vacuum, deposition, lithography, strong fields, cryogenics, hazardous chemistry, and advanced state identification require partner facilities and human/local interlocks. Software cannot override them.
7. **Receipt discipline.** Confirmatory credit requires frozen questions, cohorts, calibrations, preprocessing, gates, immutable raw and derived inventories, independent review, and a Decision bounded by the WorkSpec ceiling. Failed runs remain visible with `credit=false`.

## Disposition ceiling

PASS grants only the WorkSpec's Rung-0 documentation/planning claim: an honest, staged, falsifiable native-substrate engineering specification exists. It grants no fabricated or functioning device, skyrmion identity, LLG/Thiele-to-Lohe equivalence, autonomous or in-situ learning, performance, energy, density, retention, phase-locking, continual-learning, Nursery, or architecture-rung credit. No experiment, Lean build, theorem check, or CI run was performed for this review.
