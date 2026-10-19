"""Run one dev job with the d199 diagnostic output path set (queue_dyn CMD lines carry no environment).
Run from v09 with PYTHONPATH=../v15. argv: SPEC SUITE SEED PER_CUE OUTDIR DIAG_JSON"""
import os
import sys
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
os.environ["D199_OUT"] = sys.argv[6]
sys.path[:0] = [os.getcwd(), os.path.dirname(os.path.abspath(__file__))]
import run_v014_dev as R  # noqa: E402
spec, suite, seed, per_cue, outdir = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
os.makedirs(outdir, exist_ok=True)
print(R.run_job((spec, suite, seed, per_cue, outdir)), flush=True)
