# Frontier umbrella V3 — Decision

Disposition: **COMPLETE**, at Rung 0 and only for the registered infrastructure-integration claim.

I independently adjudicated WorkSpec `b6dc29582121ad8636415d68373f7f5de7090e43557eebef0b3767b28301a48f`, Candidate `0b631fc464e0a9cfb5b207a9856ccc97f8b821f25078b8f09d524605234f979a`, and software Review `7ec5d2615332bcc29d72cda11cc8e64655b22f36d248ada7e389161543246e62`. Their exact bytes form one valid causal chain. Author, producer, reviewer, and decision-maker custody satisfy the required separations. The reviewed Candidate lineage is integrated at commit `d9211986c673eaf9bcb9083567c175c6e05aaf8d`, tree `452e24cddbba7cf91e0ad470c77bfbed815dce3d`.

The Candidate content delta contains only the focused execution receipt and regenerated `generated/registry.yaml`; `Foundation.lean` remains byte-identical at SHA-256 `537210f6a8846df231521e241041a0ef3b930227f9160c606be055627e9209b8`. I independently rechecked the registered source hashes, Candidate diff, operational receipt self-hash `ec98d313a08c2c9ca533c654b130861dacdb572a9d4d57b22680b1eb93a952ee`, and its captured stdout/stderr hashes. They bind the exact command/environment, clean authority, exit 0, empty stderr, complete cleanup, and untruncated stdout SHA-256 `b1c1c0344a6b4e368179467869d68d7ea162b6a8bf4096dc204568f90793e887`, 50,094 bytes. I did not rerun Lean, GenViews, or CI.

Credit is granted only for integration visibility: in the sealed run, an initially package-empty guarded worktree clonefile-seeded the verified canonical package cache, used the pinned absolute Lake launcher to build Foundation, regenerated the registry, and recorded the sixteen registered Rung-0 proven/sorry-free nodes exactly once among 368 total.

The failed predecessor Candidates remain uncredited. This Decision does not convert their failed or timed-out executions into evidence. It grants no ODE existence or regularity, trained-transformer correspondence, continual-learning or overcapacity law, runtime refinement or atomicity, empirical validation, architecture promotion, or Nursery capability.
