"""Descriptive follow-up. Apply the locked filter to deposited coordinates themselves."""
from collections import Counter
import gzip
import json
from pathlib import Path
import sys

import numpy as np

from contact_panel import encode, require
from fit_model import previous
from fit_verify import _pairs
from tip_archive import DOC as OLD, checked, save
from tip_audit import measured
from tip_coarse import pose


def backbone_rejections(xyz,keys):
    counts = Counter()
    for i,s,j,h in keys:
        if {s,h}!={3,4}:
            continue
        if s!=4:
            i,j = j,i
        n,hp,c,o = xyz[i,0],xyz[i,4],xyz[j,2],xyz[j,3]
        nh,ha,co = hp-n,o-hp,o-c
        norm = np.linalg.norm
        tests = dict(da=not 2.50<=norm(n-o)<3.50, ha=not 1.50<=norm(ha)<=2.50,
                     donor=(nh@ha)<np.cos(np.deg2rad(40))*norm(nh)*norm(ha),
                     acceptor=(-co@ha)<np.cos(np.deg2rad(70))*norm(co)*norm(ha))
        failed = [k for k,v in tests.items() if v]
        require(failed,"backbone rejection")
        counts.update("fail_"+k for k in failed)
        if len(failed)==1:
            counts["alone_"+failed[0]] += 1
    return counts


def audit_screen(source):
    raw = json.loads(gzip.decompress(checked(OLD/"audit.json.gz")))
    assay = json.loads(gzip.decompress(checked(source/"side-only.json.gz")))
    summary = {}
    totals = Counter()
    for (p,c),rows,picks in zip(previous("side-only").items(),assay["rows"],assay["starts"],strict=True):
        aa = np.array(c["sequence"],np.int32)
        t = c["starts"][0]
        groups = raw["native"]["living"][p]["common"]["groups"]
        empty = {(g["i"],g["slot"]) for g in groups if g["B"]>g["I"]==0}
        _,bb,side,_ = measured(p)
        require(np.array_equal(bb,t["bb"]),"measured backbone")
        atoms = [{k:v for k,v in z.items() if k!="OXT"} for z in side]
        wide = set(_pairs(aa,t,atoms,False))
        narrow = set(_pairs(aa,t,atoms,True))
        known = {(g["i"],g["slot"],j,h) for g in groups for j,h,*_ in g["atom_hits"] if g["i"]<j}
        require(wide==known and narrow<=known,"fixed measured support")

        def positive(pairs):
            return {site for a,b,c,d in pairs for site in ((a,b),(c,d)) if site in empty}

        def predictions(arm):
            return {tuple(v[:4]) for v in rows[arm][picks[arm]]["hits"]}

        old = predictions("L_held_wide_live") & known
        kept = predictions("gate_only") & known
        before,after = positive(wide),positive(narrow)
        old_tp = positive(old)
        gone = old_tp-positive(kept)
        recoverable = positive(old & narrow)
        counts = Counter(measured=len(before),retained=len(after),
                         matched=len(old_tp),lost=len(gone),lost_with_valid_pair=len(gone & recoverable),
                         pairs=len(wide),kept_pairs=len(narrow))
        for key in wide:
            cls = ("backbone","mixed","side")[(key[1]==5)+(key[3]==5)]
            counts[cls]+=1
            counts[cls+"_kept"]+=int(key in narrow)
        counts.update(backbone_rejections(pose(aa,t),wide-narrow))
        summary[p] = dict(counts=dict(counts),retained_pairs=sorted(narrow),
                          rejected_pairs=sorted(wide-narrow),lost_sites=sorted(gone),
                          lost_with_valid_pair=sorted(gone & recoverable))
        totals.update(counts)
    return dict(total=dict(totals),by_target=summary)


if __name__=="__main__":
    save(Path(sys.argv[2]),encode(audit_screen(Path(sys.argv[1]))))
