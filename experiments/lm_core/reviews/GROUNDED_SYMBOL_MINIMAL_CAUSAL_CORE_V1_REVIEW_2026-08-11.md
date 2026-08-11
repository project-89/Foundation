# Grounded-symbol minimal causal core v1 fresh preregistration review

Verdict: **FATAL — narrow chance-law defect**

Work item: `LMWORK-0024`

Reviewed source commit: `766374735727731ebf2830287d29e3e52bb6ac49`

Submission event: `20260811T231050Z-LM-CORE-RIG-decision-369c5f4257bb`

Protocol SHA-256: `ea3e531cbae81c91d70e85bc6dd10042be6903fc68692ebe6a87fd7b16d62f41`

## Decisive defect

Section 4.3 applies an exact `Binomial(32,1/2)` cutoff to frozen stochastic
controls, but the preregistration freezes no itemwise-independent Bernoulli law
for those controls. In particular, N4 contains one shared set of frozen random
bridge parameters and specifies neither its exact distribution nor per-item
independence. N2 also invokes the `p=1/2` null without an exact probability law.

A contract-conforming countermodel is a frozen random bijection between the two
carrier distinctions and the two actions, chosen by one fair bit `r` and given
no action-consequence history. For the fixed hidden orientation `h`:

- if `r = h`, the arm scores `32/32`;
- if `r != h`, the arm scores `0/32`; and
- therefore `P(score >= 24) = 1/2`, not approximately `0.0035`.

The published cutoff is arithmetically correct only under the missing IID law:

- `P[Binomial(32,1/2) >= 24] = 15033173 / 2^32 = 0.0035001833457499743`;
- `P[Binomial(32,1/2) >= 23] = 43081973 / 2^32 = 0.010030803503468633`.

Thus `24/32` is the correct one-sided `alpha < .01` threshold for 32
independent fair actions, but the preregistration does not establish that
sampling model. A declared control can cross the advertised bar with
probability one-half.

## Smallest lawful repair

A versioned amendment must do one of the following before construction:

1. freeze an exact null-generation algorithm producing itemwise-independent
   fair actions, with deterministic item keys, seed/nonce custody, no retry,
   and replayable draw order; or
2. replace the binomial thresholds with the exact finite randomization
   distribution induced by each shared-parameter control.

The repair must also state which null law governs N2 and N4 separately. No
construction authority follows from this review.

## Checks that passed

Independent arithmetic confirmed:

- build cohort `2 * 4 * 2 = 16`;
- qualification cohort `2 * 2 * 2 = 8`;
- scoring cohort `2 * 4 * 4 = 32`;
- within-class invariance pairs `2 * C(16,2) = 240`;
- cross-class discrimination pairs `16 * 16 = 256`; and
- any deterministic carrier-independent fixed action scores exactly `16/32`.

The document otherwise contains the required pre-model physical relation,
hidden-orientation custody, phase-boundary closure, two external consequences,
effect-level action substitution, planted-positive credit ceiling, aliased
unreachable case, required controls, separate narrow sentences, and absolute
eleven-token precedence.

The source commit adds exactly one preregistration file. Submission changes
only its decision event and `ready` to `submitted` transition; handoff adds only
its event. `allowed_command_ids` is empty. No implementation, runner, seed,
command, pilot, qualification, model, result, or scientific execution exists.

## Independence and scope

This was a fresh preregistration review. The reviewer did not author the
document, build an implementation, materialize a seed, or run the protocol.
The FATAL is limited to the missing null law; it neither erases the surviving
design work nor grants any scientific, integration, capability, or rung credit.
