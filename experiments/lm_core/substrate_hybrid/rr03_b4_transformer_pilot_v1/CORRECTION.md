# B4 source correction: generation 1, sole bounded recheck

Prospective note, committed before implementation. Same Work
lmw2-6442aeb3ab1f76b61477cb28cfdb1a54, correcting Decision
2e940ac5d2f0b660ba53008776a1b45daa8f57db609682e885b4a623c805d102.
Original Spec26886119d18a0160be1801280f777fe46575e9bd7840b3b43d9f64e87e45a506,
Candidatee8ce30656c7316d84dc408fb4defb0ea78b173b9e1b301a66b6a127ae8ec807f
and FATAL8ecfe3f89a0f7b0b56e26c8164ae9df4957d57d17009281fc9bdfadcb4164d5c
remain immutable. All 23 source tests passed, but independent review identified
startup raw/process custody, terminal-summary sealing, and explicit import-pin
closure defects. No B4 model, learner or pilot has run.

Only the eight paths enumerated in the Decision may change. backend.py will
contain a B4-local audited Worker retaining the inherited bounded exchange,
strict decoding, drain and accepted quiescence semantics. Persist each observed
stdout chunk before parsing, including startup and trailing malformed output;
keep worker ownership in the budget even if constructor assignment fails.
runner.py will enumerate those owned workers and preserve primary, cleanup and
summary failures separately. results.py will provide an explicitly invalid,
incomplete fixed-denominator fallback with metrics withheld, not repaired data.
Original raw rows remain stored; failed-call costs are unknown, not zero.
artifacts.py may support the bounded raw/terminal custody only if needed.

Preserve the 23 existing behavioral test assertions and add only fake
pipes/selectors/budgets/startup/decode/drain/summary failures and static import
closure regressions. Pin the complete reachable local Python import closure,
including package initializers, alongside existing model/runtime locks. Static
AST source inspection is not model or learner execution. No exploratory test,
real-child fixture, model call, sampler, pilot, compiler, cache restore or network.

CONTRACT.md, IMPLEMENTATION_BOUNDARIES.md, README.md, protocol/prompt, corpus,
grammar, experiment/arms/config, model worker and accepted B2/shared helpers
remain byte-identical. Frozen inputs SHA
5836b193eeafb9b61e4dd186a9bf2dbdf48f86caf735e236ee4dcb038d0593de;
prompt SHA d249b0850123409e89f7090848e5a24026e6c46ce293a8213537caa076027514.
Do not expand eight-slot history or weaken the grammar comparator. Historical
failure can include capacity eviction; grammar ties/wins defeat necessity.

Use one canonical same-Work g1 Spec citing the correcting Decision, not a new
registrar Work. Exactly one source-only g1 invocation, at most 279 seconds,
20 GiB disk floor and 16 MiB streams. Prior native duration20.762354 plus279
is below the original300-second aggregate ceiling. One final independent
SOFTWARE recheck and distinct Decision; no further correction or budget reset.
Prospective main placement is UNQUALIFIED. A separately frozen/registered pilot
requires earned source acceptance. No scientific, registry, hypothesis-state,
architecture, rung, full-B, infinite-learning or runtime-performance credit.
