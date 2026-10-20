# d230 audit (2026-10-20): evidence behind DESIGN 11.1 and 11.2

These scripts ran against the code of commit e5699eac6 (the minimal scaffold before the fixes of 2a9672ea4, and the
since-removed continuous_substrate.py). To reproduce: `git worktree add /tmp/e5699 e5699eac6`, point the scripts' V15
path at /tmp/e5699/experiments/lm_core/nursery_gate_v0/v15, and run them with that tree's python path.

| file | what it measured | used in |
|---|---|---|
| audit_discrete.py, disc_*.json/.log | V1 multi-cue (4 cues; 3 for chain42), frozen label-free eval on exact and noisy cues, seeds 42/101-104 and cue seed 42; `*_notriad` with the triad off | 11.1 "1.0 / 0.81 / 0.31 / 1.0 / 0.88 with the triad on, 1.0 with it off"; 11.2 triad finding |
| cap_{8,12,16,20}_notriad.json/.log | V1 capacity with the triad off (seed 42/0, cue seed 1) | 11.2 "8 / 12 / 16 cues 1.0, 20 cues 0.73" |
| audit_v2_similar.py, v2_similar.log | V2 split bookkeeping (force_new_register deletes the rival prototype) and label-routed presentations | 11.1 V2 row |
| audit_continuous.py | continuous_substrate claims with matched twin controls (output below) | 11.1 continuous rows |
| audit_continuous2.py | 1e-6 kick divergence; learned L phase over long horizons (output below) | 11.1 continuous learning row |
| audit_continuous3.py, cont3.log | phase-aligned history difference after [A,B] vs [C,B] | 11.7 notes |
| calibrate_theta.py | routing-table-only replay for theta_match (ran against 2a9672ea4's Prototype) | 11.3 |

## audit_continuous.py output (verbatim)

```
== A. coupling into/out of L at birth ==
max|C[L,:]|=0  max|C[:,L]|=0  max|C[P,H]|=2.76  mask allows L-L: True  L-H: True

== B. impulse twin (same seeds, same elapsed time; one pulsed, one not) ==
seed 0: max|dL|=0  max|dP|=0.974  max|dH|=1.15  | test metric pulsed=0.441 unpulsed=0.441
seed 1: max|dL|=0  max|dP|=2.22  max|dH|=2.67  | test metric pulsed=0.460 unpulsed=0.460
seed 2: max|dL|=0  max|dP|=2.32  max|dH|=1.95  | test metric pulsed=0.597 unpulsed=0.597

== C. accumulation metric with and without inputs ==
inputs ON : raw corr 3v2=0.988 3v1=0.944 | block-centered 3v2=0.905 3v1=0.632
inputs OFF: raw corr 3v2=0.997 3v1=0.975 | block-centered 3v2=0.987 3v1=0.835
different organism + different inputs vs original final state: raw amp corr=0.893

== D. real history dependence: twins see [A,B] vs [C,B]; how much of the A-vs-C difference survives? ==
seed 0: after A vs C  P=0.323 H=0.332 L=0 | after shared B  P=0.261 H=0.274 L=0 | H diff over +1000 free steps: 0.182 0.171 0.307 0.530 0.380
seed 1: after A vs C  P=0.388 H=0.425 L=0 | after shared B  P=0.430 H=0.465 L=0 | H diff over +1000 free steps: 0.599 0.697 0.662 0.645 0.721
seed 2: after A vs C  P=0.135 H=0.135 L=0 | after shared B  P=0.046 H=0.036 L=0 | H diff over +1000 free steps: 0.014 0.007 0.004 0.003 0.003

== E. continuous learning: target-specific? persistent? (16 seeds, structure=rng=seed) ==
no learning : final action == 0 on 0.31 of seeds | action==target during 10 later windows (no learning): mean 0.38
learn->0    : final action == 0 on 1.00 of seeds | action==target during 10 later windows (no learning): mean 0.96
learn->1    : final action == 1 on 1.00 of seeds | action==target during 10 later windows (no learning): mean 0.94
```

## audit_continuous2.py output (verbatim)

```
== F. twin divergence from a 1e-6 perturbation of the hidden state (no inputs) ==
seed 0: 5.1e-08 4.6e-08 5.5e-08 1.5e-07 5.3e-08 4.0e-08 4.2e-08 5.5e-08 3.9e-08 3.8e-08
seed 1: 5.2e-08 5.0e-08 5.1e-08 4.9e-08 5.2e-08 4.9e-08 4.9e-08 5.4e-08 4.9e-08 4.9e-08
seed 2: 9.6e-08 9.2e-08 9.1e-08 9.0e-08 9.0e-08 9.0e-08 8.9e-08 8.9e-08 8.9e-08 8.9e-08

== G. learned L phase over a long horizon (learn->0 for 20 epochs, then 60 windows of 50 steps, no learning) ==
fraction decoding the trained action, by 10-window bin (each bin = 5 time units): 0.97 0.70 0.66 0.57 0.46 0.74
```

The independent review's scratch scripts (replay_routing.py: routing-only replay reproducing every d230 allocation and
recycle count; vigilant_keys.py: the withdrawn vigilant variant's key drift) are in ../d230_review/.
