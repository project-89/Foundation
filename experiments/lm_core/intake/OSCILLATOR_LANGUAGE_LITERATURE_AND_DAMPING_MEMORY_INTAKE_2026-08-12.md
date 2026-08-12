# Oscillator language literature and damping-memory intake — 2026-08-12

Status: user-supplied, externally sourced, unadjudicated intake. This document
grants no evidence, execution, architecture, formalization, or capability
credit. It preserves candidate observations and questions for later scoped
review.

## External source A — Kuramoto Attention

- Joshua Nunley, *Kuramoto Attention: Synchronizing Self-Attention on the
  Torus*, arXiv:2606.11585v2, 2026-06-26.
- Abstract page: <https://arxiv.org/abs/2606.11585>
- PDF URL: <https://arxiv.org/pdf/2606.11585>
- Retrieved PDF SHA-256:
  `7df59c1537a2bb89a18425347807530b04930d51895d3e4f4926a8c8685a84e2`.

Candidate observation: the paper gives each token a vector of phases on a
torus, uses softmax attention as a content-dependent coupling matrix, and uses
the tangent component of the attention-weighted circular mean as its value
update. With the attention matrix held fixed, that direction is exactly the
Kuramoto coupling term. The implemented model still uses learned dense gates,
backpropagation, softmax selection, and a SwiGLU feed-forward block. Its
fixed-attention single-step identity must not be promoted to a global descent
law for the complete state-dependent layer without a separate proof.

Candidate empirical observation: the paper reports competitive small
character/byte language modeling at approximately one and five million
parameters. At five million parameters it reports a CodeParrot advantage over
its matched transformer. On enwiki8 the Kuramoto model has a slightly better
median but an all-seed mean affected by one poor run. These results are design
inputs, not Foundation evidence, until independently reproduced and reviewed.

## External source B — Frustrated Synchronization Network

- Joshua Nunley, *Attention as Frustrated Synchronization*,
  arXiv:2606.18694v1, 2026-06-17.
- Abstract page: <https://arxiv.org/abs/2606.18694>
- PDF URL: <https://arxiv.org/pdf/2606.18694>
- Retrieved PDF SHA-256:
  `1eda62ffaabc1e0feefa28a2800c78b4409abd8751bc0242919b8605d7bed427`.

Candidate observation: the paper separates retrieval from continuation. It
couples the current token to the successor of an attended past token, using
the identity

`sin(theta[u+1] - theta[t]) = sin((theta[u] - theta[t]) + delta[u])`,

where `delta[u] = theta[u+1] - theta[u]`. The observed past transition thus
occupies the algebraic slot of a data-dependent Sakaguchi frustration angle.
The learned value kernel also contains multiple harmonics and signed
attractive/repulsive components. This is potentially relevant to transition
reading, directed connection laws, and retrieval-to-continuation, but it is
not by itself evidence of persistent sequence storage or autonomous target
generation.

Candidate empirical observation: the paper reports a character-level
language-modeling advantage concentrated on repeated-substring continuation.
The load-bearing delay removal is only a short, single-seed screen; static
frustration phases are reported as nonessential at convergence; some runs
plateau or diverge; and larger-scale cells use few seeds. The phrase
"long-range copying" describes match depth, not the distance to the retrieved
occurrence. A fresh review should also resolve an internal description
conflict: Section 5 characterizes the `no-phase` arm as removing static
frustration phases, while Appendix B says that configuration removes the
harmonic kernel entirely.

Candidate winding observation: the paper reports that its SwiGLU block reads
unwrapped phase coordinates and therefore sees accumulated winding that a
strictly periodic phasor block cannot see. This suggests testing an explicit,
typed winding register rather than allowing universal-cover information to
leak through an implementation variable. It does not validate any existing
Foundation winding mechanism.

## User-supplied collaborator hypothesis — lambda and passive memory

The supplied account describes a learned, globally bounded `lambda` as the
maximum restoring force pulling an oscillator toward neutral, distinct from
the coupling field `K`. Lower lambda reportedly produces more persistent
vibration and better performance on a simple temporal tone test; higher lambda
reportedly produces cleaner present-signal transduction and faster forgetting.
The current source supplies no exact update equation, implementation bytes,
raw results, task definition, or independent review.

Candidate interpretation: in a linear leaky approximation
`dx/dt = -lambda*x + B*u(t)`, the impulse trace decays as
`exp(-lambda*t)` and its nominal time constant is `1/lambda`. Lower damping can
therefore preserve recent-input information longer, while also increasing
ringing, overlap between successive inputs, noise sensitivity, or instability.
If lambda is a force cap rather than a linear coefficient, this interpretation
is only qualitative and the decay law is state dependent. In the conventional
Stuart-Landau normal form, a parameter often named lambda instead controls
linear growth and the Hopf transition; that is a different quantity again.

Scope rule: residual oscillation is only a candidate fading-memory carrier.
It becomes useful memory only if past inputs remain discriminable, causally
load-bearing, and readable on held-out episodes. It is not durable learned
memory, restart retention, associative storage in `K`, or sequence memory by
mere persistence.

## Candidate bounded follow-up questions

1. Obtain and bind the exact lambda equation and implementation before assigning
   a physical meaning to the parameter.
2. Separate present-input fidelity, impulse decay, delayed-input decoding,
   nonlinear processing, noise rejection, sequence-order decoding, and
   stability rather than combining them into one "quality" score.
3. Compare one global lambda with a frozen heterogeneous time-scale design:
   fast transducer modes, slow resonant modes, and a distinct persistent
   coupling-field carrier.
4. Test successor-conditioned coupling against present-state synchronization
   with causal prefix-only inputs and a converged multi-seed delay ablation.
5. Test explicit winding ownership against wrapped phasor-only state and
   accidental access to unwrapped coordinates.
6. Treat the Winfree Oscillatory Neural Network as a separate candidate
   architecture family: its receiver sensitivity and sender influence split
   may inform directed interaction design, but it does not presently establish
   memory or superiority as the Living Mind substrate.

These are proposed questions only. No experiment, work registration, or
formalization is authorized by this intake document.
