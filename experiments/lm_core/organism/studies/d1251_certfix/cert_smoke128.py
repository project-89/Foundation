"""cert_smoke128.py RUN.json STUDIES: the read certificate on the rung's 128-back smoke, loaded as the smoke's own
wrapper loads the probe (history_world.EVAL_PER_COMBO = 1), with the repaired read_cert.py."""
import importlib.util
import os
import sys

run_json, ST = sys.argv[1], sys.argv[2]
sys.path.insert(0, os.path.join(ST, "d1213_law"))
spec = importlib.util.spec_from_file_location("run_probe", os.path.join(ST, "d1213_law", "run_probe.py"))
rp = importlib.util.module_from_spec(spec)
sys.modules["run_probe"] = rp
spec.loader.exec_module(rp)
rp.hw.EVAL_PER_COMBO = 1
sys.path.insert(0, os.path.join(ST, "d1215_homeostasis"))
import read_cert
c = read_cert.certify(run_json, rp=rp)
print(f"cert: replay identical {c['replay_identical']}, bound holds {c['bound']['holds']} (max column {c['bound']['max_column']:.4f}), "
      f"owner recalls {c['owner_recalls']} ({c['seconds']:.0f}s)")
