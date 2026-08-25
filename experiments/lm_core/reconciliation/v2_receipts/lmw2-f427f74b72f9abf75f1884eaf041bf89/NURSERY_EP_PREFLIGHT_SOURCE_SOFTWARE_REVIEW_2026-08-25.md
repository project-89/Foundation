# Nursery EP canonical-preflight source software Review

Verdict: **PASS**

WorkSpec `cac2776498fd1799b26eb2d85c03e189556721b94483ec0d484f524c63cafdf6` and Candidate `0ac2c91ca1c55ba87819c2af2c24278b47143c1a536b3e0ca3b380e1bda16369` bind one exact engineering qualification. The command passed 70 Foundation/control tests plus two transaction tests in 82.374831 seconds, with clean Git status, no lifecycle errors, and no scientific execution.

The defect was a duplicated attempt census: `research_executor` ignored typed `candidate_readiness` receipts, while `foundationctl recorded_command_attempts` read the same run's terminal state and treated it as spent. The correction first validates the immutable regular receipt; when its command ID matches and its mode is exactly `candidate_readiness`, the whole run directory is excluded before the fallback state census. Every other receipt and receiptless state retains the prior fail-closed behavior.

Adversarial checks resisted:

- A `scientific_execution` receipt still counts as spent.
- A receiptless preparing/partial state still counts as spent.
- A readiness receipt for another command cannot suppress the selected command's state.
- Unsafe receipt paths, non-regular files, and multi-link records remain rejected.
- Malformed JSON still fails closed through the existing strict reader.
- Preflight still requires `execution_ready`, `--no-seal-candidate`, exact packet executor, exact scope, clean symbolic main, executable command, matching environment identity, disk floor, and empty activity/session collisions.
- Executor one-shot and publisher `scientific_execution` checks remain unchanged.
- The policy recovery record exactly binds the new `foundationctl` bytes, Git blob, and SHA-256; live activation routing passes after commit.
- The source qualification directly runs both preflight tests and all 68 prior readiness/executor/publisher tests.

The producer delta is limited to the focused operational receipt, Candidate object, and handoff event. No seed, RNG, lease, result, RunReceipt, or corpus exists.

PASS with no punches. Grant only the exact rung-0 preflight-source claim. No experiment, empirical result, hypothesis support, retry, Nursery capability, Living Mind capability, or architecture credit follows.
