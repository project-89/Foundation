# EP V4 scientific 009 blocked Decision

Date: 2026-08-24  
Role: `decision_maker`  
Actor: `fresh-ep-v4-009-refusal-adjudicator-recovery`  
Session: `20260824T150730Z-fresh-ep-v4-009-refusal-adjudicator-recovery-d8e18594`

## Bound authority

- Work: `lmw2-9e6b3786425268be64b74464e21141d5`
- WorkSpec: `171d647ebfa3f249cb19e22147ec6073dad472de0a61bdae3ff1d1488d575f1b`
- Candidate: `56e766e7a88c34adec374d5cf0a6c205d89377b03527e370fc79b68770ca39e6`
- Terminal software Review: `d95750fbb8b788df89965ae9724081dfc1114f251b444f2289893cf5c5a061b4` (`FATAL`)
- Review evidence: `89635b292d8a41f01c959270160f26416cd2c54ca0d6ed396d84896af10fcf27`
- Adjudication base commit: `d8e185948f08f3f4a2b55adee986139660e0f3ae`
- Adjudication base tree: `f4e6eab344fb41f9fbf27ea875daaad22fed88f8`

## Static evidence ruling

The applicable FATAL Review is dispositive. The sole governed invocation was deterministically refused before executor dispatch because the explicit single-work dormant-grandfather acknowledgement was absent. The refusal is not scientific execution and cannot be laundered into a result.

The evidence also binds the negative state: execution did not start; no scientific lease or output was created; scientific RNG was not instantiated; and no immutable RunReceipt exists. The spent invocation grants no retry or recovery authority.

## Decision

Disposition is `blocked`. Deny the sole generation-0 Rung-0 scientific-execution claim and grant nothing. Integration commit and tree are null. Correction and supersession edges are empty. The narrowed scope is exactly the registered WorkSpec scope and creates no additional authority.

Retry is false. Execution, lease, output, RNG, and RunReceipt are false. No scientific, empirical, result, integration, architecture, safety, Nursery, device, or capability credit is granted.

## Independence and method

This Decision is made under a fresh `decision_maker` actor and session distinct from the author, producer, and terminal reviewer custody bound by the causal inputs. The adjudication is a static redacted audit of the exact authority objects and committed FATAL report. It performs no tests, strict check, render, scheduling, preflight, production, execution, recovery, legacy handoff, or main-branch mutation.
