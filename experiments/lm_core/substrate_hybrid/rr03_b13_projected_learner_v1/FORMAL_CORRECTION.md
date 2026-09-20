# B13 sole formal correction, generation 1

The initial formal Work `lmw2-e7f14aea38456499f2619f8df8e4fa0f`
failed. Spec `6b8c07e1e6e509ddb37f8a767f973952b73dd648893fa3317fdffbcf87531f8a`
and Candidate `561a29a3c38cb6edb5f8235cf2c4a21eefccb9f0004071f2294180658e24cb2d`
remain immutable. FATAL Review
`c3384912f8bd1dcc468ed597753bc675391755684ff4e0e241736659305d86ab`
and CORRECTED Decision
`5299ae5d9fecb124e167d2795c5c056dee12cbd728aeeb18827622bd374e18e1`
authorize only the same Work's generation 1, not another unbounded attempt.
The failure, raw stdout/stderr, Review and Decision are preserved in the Work's
receipt directory; negative-evidence integration closed at `874798df`.

The initial audit reached all 35 declaration markers and printed all 24 axiom
reports but failed in three proof bodies. `dot_update` unfolded dot before
update, leaving a newly introduced nested dot unreduced. The two pointwise
Vec2 proofs left explicit Fin constructor lookups for arithmetic tactics.
Ten reports therefore contained `sorryAx`, including dependent declarations.
No authored escape was present; no whole-module qualification was earned.

Exactly these proof bodies change: `dot_update` unfolds update before dot;
`two_state_bound` reduces each Fin case to its scalar inequality with `change`;
`two_state_revision` uses the already stated readout identity and reduces each
Fin case to a scalar ring identity. Definitions, theorem statements/hypotheses,
24-owned inventory, namespace and axiom budget are unchanged. No evaluation
cue, label, sampler, learner test or compiler probe was used to select a fix.

The only Python change is the authorized reduction of formal_check.py's
subordinate Budget literal from 870 to 570 seconds. Learner, controls, driver,
fixtures and all performance gates are byte-identical to accepted source.
Original source_pins.json and formal_manifest.json remain unchanged as g0
provenance. The new formal_corrected_pins.json copies their 192-file inventory,
changes only the two authorized source hashes, and adds this note (193 pins).
New formal_retry_manifest.json supplies correction command metadata; it is NOT
a fresh registration. The authoritative same-Work generation-1 WorkSpec must
be published by the native broker with the predecessor and corrective Decision.

One corrected native process cap is 600 seconds; subordinate audit cap is 570.
Actual summed native wall, including measured preparation, must remain <=900:
134.52793 seconds was already spent, leaving 765.47207. The native process-wait
timeout does not itself bound cache/setup work. The coordinator must monitor
from correction launch, request native stop before aggregate exhaustion, and
deny qualification on any actual total above900 even if compilation succeeds.
No hard end-to-end containment claim is made. Registration/coordination time is
separate, but native preparation is not removed from the aggregate accounting.

Freeze and independently inspect these exact postimages and reversible stdin
hash before the sole explicit --allow-new-attempt run. Require exit0, 35 ordered
markers, 24 distinct allowed-axiom reports and independent corrected formal
Review/Decision. No further correction follows automatically. No toy until
formal acceptance and separate registration. This remains a finite rational
certificate-consumer bridge, not a Python/Gram-Schmidt/oscillator refinement,
actual cue-family feasibility proof, empirical learning result or milestone
closure.
