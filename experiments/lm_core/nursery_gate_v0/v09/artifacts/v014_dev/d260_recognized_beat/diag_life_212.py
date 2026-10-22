import json, sys, numpy as np
sys.path.insert(0, ".")
import derive_selfmoving as D
from collections import Counter
kind, seed, res, rows = D.diag46_job(("life", 212))
fr = [r for r in rows if r["fired"]]
ev = [r for r in fr if not r["learn"]]
print("fires", len(fr), "eval fires", len(ev))
print("eval fires by presented cue (P's best cue):", Counter(r["P_cue"] for r in ev).most_common(6))
print("matched register / its key's cue:", Counter((r["m"], r["key_m_cue"]) for r in ev).most_common(6))
print("L code agreement of eval fires: median %.2f, q10 %.2f" % (np.median([r["L_code_agree"] for r in ev]), np.quantile([r["L_code_agree"] for r in ev], 0.1)))
print("match of eval fires: median %.3f" % np.median([r["match"] for r in ev]))
for r in ev[:4]: print(r)
