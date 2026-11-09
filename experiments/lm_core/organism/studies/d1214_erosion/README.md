# d1214_erosion: the tools behind DESIGN 11.214's late-erosion findings

DESIGN 11.214's entries from 2026-11-08 cite their tools as "scratchpad d1214/...". That scratchpad is a session
directory under /private/tmp, which has been wiped before (2026-10-23). `scratch/` keeps a copy of every tool, launcher and
text analysis it held on 2026-11-08 at about 20:00. The layout is unchanged, so `scratchpad d1214/cont/judge_c1.py` is
`scratch/cont/judge_c1.py`.

Not copied:
- outputs: pickles, npz traces and run JSONs (about 205 MB);
- the DESIGN drafts (design_entry_*.md), which are in DESIGN itself;
- earlier backups (*.v1-v3.py);
- the Lean integration helpers (lean_finish*.sh, atlas_mc*.py).

The scripts keep their absolute paths: to the scratchpad, to the run snapshots (run-5b55b83a2) and to
foundation-runs/d1213. They are records of what ran, not packaged tools.

| DESIGN 11.214 finding | tools |
|---|---|
| copy fidelity of the probe's checkpoints | copy_fidelity.py, .sh |
| the late misses through 11.155's cascade statistics | cascade_ladder.py, churn.py |
| the owners' answer chain, the slip | answer_chain.py; cont/chain_cont.py |
| the race-order certificate on the runs | order_cert.py, floor_cert.py, match_gap.py |
| units, winners, the frozen evaluation | eval_units.py, eval_winners.py, eval_winners_combo.py, evalp_launch.sh |
| filler counts per trial | filler_counts.py |
| the spill diagnostic (replay with recorders, pickles at P160/208) | diag/run_probe.py, diag/analyze.py, analyze2.py, diag_launch.sh |
| the continuation C0 and the causal test C1 (anscap), C2 (anscap from P0) | cont/run_probe.py, cont/mk_p0.py, cont/judge_c1.py, cont/analyze_cont.py, cont/analyze_write_lit.py, cont/ignite.py, cont/amplify.py, cont/eval_pickle.py, c1_launch.sh, c2/c2_launch.sh, cont_launch.sh |
| the recall trace (ignition, the loop below the threshold, the certificate's inputs) | trace/recall_trace.py, trace/analyze_trace.py, trace/blocks_svd.py, trace/key_currents.py, trace/*_analysis.txt |
| per-run analyses of the tag-1 runs | post_*.txt |

The measured read certificate for DESIGN 11.215's arm is a general tool, studies/d1215_homeostasis/read_cert.py.
