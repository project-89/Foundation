#!/usr/bin/env python3
"""d167: the drive read with the slow store's index and register authority (gated_read.drive_index_read) on end
states (capacity, similar14, G1, G2), against U3's routed read and the plain drive read (d159/d163 presentations and
seeds). Variants: index on / off, authority off / on (theta_auth, theta_other), rule organ in the register branch.
Output: v09/artifacts/dev/probe_d167_<state>.json
argv: STATE_PKL [OUT_TAG (added to the output name)]   (PYTHONPATH must include v15; run from v09)"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
os.environ["D158_CAPTURE"] = "0"
import json, pickle, sys, time  # noqa: E401,E402
import numpy as np  # noqa: E402
HERE = os.path.dirname(os.path.abspath(__file__))
V09 = os.path.join(os.path.dirname(HERE), "v09")
sys.path[:0] = [V09, HERE]
import learner_v015 as LV  # noqa: E402
if os.environ.get("NURSERY_F_SITE"):                # reproduce a run under another L1-law f (e.g. "2/3" for runs before
    _a, _b = os.environ["NURSERY_F_SITE"].split("/")  # the Lean f): S_law / theta_join read LV.F_SITE when called
    LV.F_SITE = float(_a) / float(_b)
import organism_w1 as ow  # noqa: E402
import gated_read as GR2  # noqa: E402
from probe_d163_read_attribution import suite_sets  # noqa: E402

VARIANTS = [
    ("drive", dict(index=False)),
    ("idx", dict(index=True)),
    ("idx_m0.05", dict(index=True, margin=0.05)),
    ("auth0.5_0.75", dict(index=False, authority=True, theta_auth=0.5, theta_other=0.75)),
    ("idx_auth0.5_0.75", dict(index=True, authority=True, theta_auth=0.5, theta_other=0.75)),
    ("idx_auth0.55_0.75", dict(index=True, authority=True, theta_auth=0.55, theta_other=0.75)),
    ("idx_auth0.5_0.65", dict(index=True, authority=True, theta_auth=0.5, theta_other=0.65)),
    ("idx_auth0.55_0.65", dict(index=True, authority=True, theta_auth=0.55, theta_other=0.65)),
    ("qual", dict(index=False, committed_only=True, disconnect=True)),
    ("idx_qual", dict(index=True, committed_only=True, disconnect=True)),
    ("idx_qual_m0.05", dict(index=True, committed_only=True, disconnect=True, margin=0.05)),
    ("idx_qual_all", dict(index=True, committed_only=False, disconnect=True)),
    ("idx_qual_exc0.05", dict(index=True, committed_only=True, excess_wta=0.05)),
    ("idx_qual_exc0.05_t0.5", dict(index=True, committed_only=True, excess_wta=0.05, theta=0.5)),
    ("idx_qual_exc0_t0.5", dict(index=True, committed_only=True, excess_wta=0.0, theta=0.5)),
    ("idx_qual_veto", dict(index=True, committed_only=True, disconnect=True, index_veto="auth")),
    ("idx_qual_own", dict(index=True, committed_only=True, disconnect=True, reg_count="own")),
    ("idx_qual_m0.08", dict(index=True, committed_only=True, disconnect=True, margin=0.08)),
    ("idx_qual_veto_own", dict(index=True, committed_only=True, disconnect=True, index_veto="auth", reg_count="own")),
    ("idx_auth0.5_0.65_veto", dict(index=True, authority=True, theta_auth=0.5, theta_other=0.65, index_veto="auth")),
    ("idx_auth0.5_0.75_veto", dict(index=True, authority=True, theta_auth=0.5, theta_other=0.75, index_veto="auth")),
    ("idx_qual_exc0.05_t0.5_veto", dict(index=True, committed_only=True, excess_wta=0.05, theta=0.5, index_veto="auth")),
    ("qual_exc0.05_t0.5_own", dict(index=False, committed_only=True, excess_wta=0.05, theta=0.5, reg_count="own")),
    ("idx_qual_exc0.05_t0.5_own", dict(index=True, committed_only=True, excess_wta=0.05, theta=0.5, reg_count="own")),
    ("idx_qual_exc0.05_t0.5_own_veto", dict(index=True, committed_only=True, excess_wta=0.05, theta=0.5, reg_count="own",
                                             index_veto="auth")),
    ("idx_qual_exc0.05_own_veto", dict(index=True, committed_only=True, excess_wta=0.05, reg_count="own", index_veto="auth")),
    ("idx_qual_exc0_t0.5_own_veto", dict(index=True, committed_only=True, excess_wta=0.0, theta=0.5, reg_count="own",
                                          index_veto="auth")),
] + [(f"idx_qual_exc0.05_t0.5_own_kveto{kap:g}", dict(index=True, committed_only=True, excess_wta=0.05, theta=0.5,
                                                    reg_count="own", index_veto="auth_key", veto_kappa=kap))
     for kap in (0.7, 0.75, 0.8)]
# d172: DI_KW_V3 and the re-entrant beat (the physical chaining hop); D167_ONLY=name,name,... runs a subset
_V3 = dict(theta=0.5, g=0.25, r=2.0, r_fam=2.0, margin=0.05, index=True, committed_only=True, excess_wta=0.05,
           reg_count="own", index_keys="phys")
VARIANTS += [("v3", dict(_V3)), ("v3_hop_best", dict(_V3, hop="best")), ("v3_hop_q", dict(_V3, hop="q"))]
if os.environ.get("D167_ONLY"):
    _only = set(os.environ["D167_ONLY"].split(","))
    VARIANTS = [v for v in VARIANTS if v[0] in _only]


def main():
    path = sys.argv[1]
    tag = sys.argv[2] if len(sys.argv) > 2 else ""
    d = pickle.load(open(path, "rb"))
    org = ow.Organism.from_checkpoint(d["org"])
    lr = pickle.loads(d["lr"])
    seed, suite = int(d["seed"]), d["suite"]
    world, sets = suite_sets(suite, seed)
    codes = world.action_codes
    out = {"state": os.path.basename(path), "suite": suite, "seed": seed, "F_SITE": float(LV.F_SITE), "acc": {}, "branches": {}}
    t0 = time.time()
    for name, cues in sets.items():
        rng = np.random.default_rng([seed, 1520, len(name)])
        C, M, T = [], [], []
        for c in cues:
            x, m = world.present(c, rng, 8)
            C.append(x); M.append(m); T += [world.rule[c]] * 8
        C, M, T = np.concatenate(C), np.concatenate(M), np.array(T)
        acc = {"routed": float((np.asarray(lr.respond(org, None, C, M, world, rng=np.random.default_rng([seed, 1521]))) == T).mean())}
        br = {}
        for vname, kw in VARIANTS:
            a, b = GR2.drive_index_read(org, lr, C, M, codes, np.random.default_rng([seed, 1522]), **kw)
            acc[vname] = float((a == T).mean())
            br[vname] = {k: round(v, 3) for k, v in b.items()}
        out["acc"][name] = {k: round(v, 4) for k, v in acc.items()}
        out["branches"][name] = br
    out["secs"] = round(time.time() - t0, 1)
    base = os.path.basename(path).replace(".pkl", "")
    dst = os.path.join(V09, "artifacts", "dev", f"probe_d167{'_' + tag if tag else ''}_{base}.json")
    json.dump(out, open(dst + ".tmp", "w"), indent=1)
    os.replace(dst + ".tmp", dst)
    print(json.dumps(out["acc"]))


if __name__ == "__main__":
    main()
