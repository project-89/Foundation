"""Secondary side-only control on measured backbones after both primary packets close."""
from collections import Counter
import gzip
import json

import numpy as np

from check_elastic_results import measured
from check_exchange_sites import reconstruct
from contact_panel import digest, ref, require
from tip_archive import DOC, cases, checked, pack, save
from tip_metrics import block
from tip_model import predict, records, key, VARIANTS
from tip_recompute import geometry, verify


def controls(lib,dest,probes):
    # Only measured N CA C O enter this secondary prediction. The common burial
    # and proxy phase are those of the first audit (pre-existing living source).
    out = {}
    for pid,case in zip(ref.PRIMARY_PDBS,probes,strict=True):
        aa = np.array(case["sequence"])
        base = min(case["arms"]["living"],key=lambda t:t["eq"])
        ref_bb = measured(pid)[1]
        t = dict(bb=ref_bb.tolist(),phase=base["phase"],eq=0.,
                 terms=dict(clash=0.,polar=0.,disulfide=0.))
        t["sites"] = [[i,s,b,h,0.] for (i,s,*_), (b,h) in
                      zip(base["sites"],reconstruct(aa,t),strict=True)]
        starts = [dict(t,phase=[(x+j*4)%12 for x in t["phase"]]) for j in range(3)]
        rows = predict(lib,dict(sequence=case["sequence"],arms={"living":starts}))["living"]
        out[pid] = dict(sequence=case["sequence"],starts=starts,rows=rows,
                        picks={v:min(range(3),key=lambda j:z[j]["score"]) for v,z in rows.items()})
    save(dest,pack(out))


def contact_set(hits):
    return {(h[0],h[1]) for h in hits}


def control_grade(path):
    raw = checked(DOC/"audit.json.gz")
    require(digest(raw)=="954be236021af25aabfed634f78d50e1cb68e845f7fadca581bd11465278cc29",
            "measured control truth")
    audit = json.loads(gzip.decompress(raw))
    packet = json.loads(gzip.decompress(checked(path)))
    result = {}
    for v in VARIANTS:
        totals = Counter()
        parts = {}
        for pid,case in packet.items():
            truth = audit["native"]["living"][pid]["common"]
            series = records(case["rows"],*v)
            name = key(*v)
            j = case["picks"].get(name,case["picks"][key(*v[:2],False)])
            aa = np.array(case["sequence"],np.int32)
            r,t = series[j],case["starts"][j]
            require(j==min(range(3),key=lambda i:series[i]["score"]),"secondary pick")
            verify(aa,t,r,v[2])
            hit,internal,clashes = geometry(aa,t,r)
            c = Counter()
            for g in truth["groups"]:
                idx = g["i"],g["slot"]
                known = contact_set(g["atom_hits"])
                found = contact_set(hit.get(idx,[]))
                if g["B"]<=g["I"] or g["I"]!=0.:
                    continue
                c["empty"] += 1
                c["measured_partner"] += bool(known)
                c["any_partner"] += bool(found)
                c["same_partner"] += bool(known & found)
                c["unobserved_only"] += bool(found and not known & found)
                c["still_empty_with_partner"] += bool(known and not found)
                c["missed_by_proxy"] += bool(known and g["proxy"]==0.)
                c["recovered_miss"] += bool(known & found and g["proxy"]==0.)
                c["covered_same"] += bool(known & found and internal.get(idx,0.)>=g["B"])
            observed = set(map(block,truth["heavy"]))
            predicted = set(map(block,clashes))
            old = set(map(block,truth["coarse"]))
            false = old-observed
            introduced = predicted-observed-old
            c["old_false"] += len(false)
            c["old_false_cleared"] += len(false-predicted)
            c["old_false_retained"] += len(false & predicted)
            c["new_false_groups"] += len(introduced)
            c["unconfirmed_cost"] += sum(z[6] for z in clashes if block(z) not in observed)
            c["new_unconfirmed_cost"] += sum(z[6] for z in clashes if block(z) in introduced)
            totals.update(c)
            parts[pid] = dict(c)
        result[key(*v)] = dict(total=dict(totals),by_target=parts)
    return result
