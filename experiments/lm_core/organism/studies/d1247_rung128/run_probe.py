"""11.247 (draft; the entry number is the lead's): THE 128-BACK SMOKE'S PROBE, for control R-C2 only.

It runs studies/d1213_law/run_probe.py, unchanged, by path, with ONE change made from outside before its main() runs:
the evaluation's size, history_world's EVAL_PER_COMBO, is set to 1 (16 evaluation trials in place of 24 x 16 = 384).
Every other line is run_probe.py's own: the vocabulary world, the organism, the training loop, the checkpoint's deep
copy and its evaluation, the traces, the pickled organism and the read certificate (read_cert.py reads the same constant
through run_probe's `hw`, so its replay matches the run's own evaluation). At 128 back an evaluation costs about 3.3
hours (the 64-back runs' 6,000 s scaled by 129/65), so a smoke run with full evaluations would take about 8 hours; with
one trial per combination it takes about half an hour.

The smoke checks only that a 128-back run completes and records its depth (judge_128.py smoke). Its accuracies are not
read and mean nothing: 16 evaluation trials after 2 training trials per combination.

Named run_probe.py so that the shared worker cap's pattern counts it, as studies/d1215_k32/run_probe.py is (the drivers'
mine() lists run_probe.py by name). It never imports itself: the law's run_probe.py is loaded from its own path under the
module name "run_probe", which is what run_probe.main() passes to read_cert.certify.

usage (from a snapshot's studies/d388_vocab):
  python3 ../d1247_rung128/run_probe.py SEED K DEPTH OUT.json PER_COMBO EXTRA_JSON CHECKPOINTS
  (environment as for run_probe.py; PROBE_FINAL_PKL and PROBE_CERT are honoured as there)"""
import importlib.util
import os
import sys

EVAL_PER_COMBO = 1

HERE = os.path.dirname(os.path.abspath(__file__))
LAW = os.path.join(HERE, "..", "d1213_law", "run_probe.py")
sys.path[:] = [p for p in sys.path if os.path.abspath(p or os.curdir) != HERE]
spec = importlib.util.spec_from_file_location("run_probe", LAW)
rp = importlib.util.module_from_spec(spec)
sys.modules["run_probe"] = rp
spec.loader.exec_module(rp)
if not hasattr(rp.hw, "EVAL_PER_COMBO"):
    raise SystemExit("history_world has no EVAL_PER_COMBO: this wrapper does not fit this snapshot")
print(f"smoke probe: history_world.EVAL_PER_COMBO {rp.hw.EVAL_PER_COMBO} -> {EVAL_PER_COMBO} (smoke only)", flush=True)
rp.hw.EVAL_PER_COMBO = EVAL_PER_COMBO

if __name__ == "__main__":
    rp.main()
