"""Reference-only audit on the previous sealed results. Never imported by the packer."""
from collections import defaultdict
import gzip
from pathlib import Path
import sys

import numpy as np

from check_exchange_sites import reconstruct
from check_rotor_readout import PDB
from contact_panel import encode, git, jobs, lp100, ref, require
from side_rotor import unit
from tip_archive import PRIOR, SOURCES, cases, pack, read, save
from tip_coarse import clashes
from tip_metrics import BB, classify, compare_clashes, heavy_clashes, hgroup


def measured(pid):
    records,ss = {},[]
    with gzip.open(PDB/f"pdb_0000{pid}.pdb.gz","rt") as f:
        for line in f:
            if line.startswith("ENDMDL"):
                break
            if line.startswith("SSBOND"):
                ss.append((line[17:22].strip(),line[31:36].strip()))
            if not line.startswith("ATOM  ") or line[21]!="A" or line[16] not in " A":
                continue
            if line[76:78].strip()=="H":
                continue
            i = line[22:27].strip()
            records.setdefault(i,{})[line[12:16].strip()] = np.array(
                [float(line[k:k+8]) for k in (30,38,46)])
    ids = list(records)
    bb = np.array([[r.pop(k) for k in BB] for r in records.values()])
    links = [tuple(sorted((ids.index(i),ids.index(j)))) for i,j in ss]
    return ids,bb,list(records.values()),links


def basis(bb):
    a = unit(bb[:,2]-bb[:,1])
    z = unit(np.cross(a,bb[:,0]-bb[:,1]))
    return np.stack((a,np.cross(z,a),z),axis=1)


def transfer(bb,side,dest):
    # Explicit post-grade oracle. Side atoms ride each local N-CA-C frame.
    rot = basis(bb).transpose(0,2,1) @ basis(dest)
    return [{k:dest[i,1]+(v-bb[i,1]) @ rot[i] for k,v in row.items() if k!="OXT"}
            for i,row in enumerate(side)]


def record(aa,t,atoms,ss=(),measured_frame=False):
    # Keep each old group identity and phase, replacing only B and I at the measured backbone.
    field = reconstruct(aa,t) if measured_frame else np.array(t["sites"])[:,2:4]
    hit_c,sc = classify(aa,t)
    hit_h,sh = classify(aa,t,atoms)
    groups = []
    for r,(b,h) in zip(t["sites"],field.tolist(),strict=True):
        i,g = int(r[0]),hgroup(int(r[1]))
        key = i,g
        groups.append(dict(i=i,slot=g,B=b,I=h,proxy=sc.get(key,0.),atom=sh.get(key,0.),
                           proxy_hits=hit_c.get(key,[]),atom_hits=hit_h.get(key,[])))
    bb = np.array(t["bb"])
    old = clashes(aa,t)
    heavy = heavy_clashes(bb,atoms)
    out = dict(groups=groups,coarse=old,heavy=heavy,clash=compare_clashes(old,heavy))
    if ss:
        linked = heavy_clashes(bb,atoms,ss)
        out.update(linked=linked,with_links=compare_clashes(old,linked))
    if not measured_frame:
        out["cost_error"] = abs(sum(r[6] for r in old)-t["terms"]["clash"])
        require(out["cost_error"]<1.e-7,"clash parity")
        require(abs(sum(1.6*max(0.,r["B"]-r["I"]) for r in groups)-t["terms"]["polar"])<1.e-7,
                "polar parity")
    return out


def describe(rows):
    def count(items):
        def has(r,f):
            return any(f(h) for h in r["atom_hits"])
        return dict(n=len(items),with_atom=sum(r["atom"]>0 for r in items),
                    fully_covered=sum(r["atom"]>=r["B"] for r in items),
                    hb=sum(has(r,lambda h:h[5]) for r in items),
                    salt=sum(has(r,lambda h:h[6]) for r in items),
                    mixed=sum(has(r,lambda h:(r["slot"]==5)!=(h[1]==5)) for r in items),
                    missed=sum(r["atom"]>0 and r["proxy"]==0 for r in items),
                    matched_empty=sum(r["proxy"]==0 for r in items))
    groups = [r for row in rows for r in row["groups"]]
    flags = [r for r in groups if r["B"]>r["I"]]
    stat = dict(groups=len(groups),deficit=count(flags),
                none=count([r for r in flags if r["I"]==0]),
                buried=count([r for r in flags if r["B"]>=.5]),
                buried_empty=count([r for r in flags if r["B"]>=.5 and r["I"]==0]),
                partial=count([r for r in flags if r["I"]>0]),
                side_flags=count([r for r in flags if r["slot"]==5]),
                clash_error=max(r.get("cost_error",0.) for r in rows))
    for k in ("bb","mixed","side"):
        stat[k] = {field:sum(r["clash"][k][field] for r in rows) for field in rows[0]["clash"][k]}
    stat["heavy_only"] = sum(r["clash"]["new_only_cost"] for r in rows)
    stat["heavy_total"] = sum(r["clash"]["new_energy"] for r in rows)
    return stat


def audit():
    lp100.check_inputs()
    refs = {p:measured(p) for p in ref.PRIMARY_PDBS}
    raw = dict(native={},probes={},panels={},links={})
    summary = dict(native={},probes={},panels={},links={},closest={})
    for p,(ids,bb,atoms,ss) in refs.items():
        raw["links"][p] = dict(ids=ids,pairs=ss,distances=[
            float(np.linalg.norm(atoms[i]["SG"]-atoms[j]["SG"])) for i,j in ss])
    summary["links"] = raw["links"]
    inputs = list(cases())
    probes = dict(zip(ref.PRIMARY_PDBS,cases(True),strict=True))
    score = read(PRIOR/"scores.json")["summary"]["eq"]
    order = read(PRIOR/"selections.json")["choices"]["eq"]
    for arm in SOURCES:
        native,probe = {},{}
        for p,v in probes.items():
            aa = np.array(v["sequence"])
            ids,bb,atoms,ss = refs[p]
            require(len(aa)==len(bb),"reference length")
            t = min(v["arms"][arm],key=lambda r:r["eq"])
            match = dict(t,bb=bb.tolist())
            native[p] = record(aa,match,atoms,ss,True)
            # Separately retain effects of the terminal carboxyl oxygen, where present.
            common = [{k:v for k,v in r.items() if k!="OXT"} for r in atoms]
            native[p]["common"] = record(aa,match,common,ss,True)
            probe[p] = record(aa,t,transfer(bb,atoms,np.asarray(t["bb"])))
        raw["native"][arm],raw["probes"][arm] = native,probe
        summary["native"][arm] = dict(all=describe(list(native.values())),
                                common=describe([r["common"] for r in native.values()]),
                                by_target={p:describe([z]) for p,z in native.items()})
        summary["probes"][arm] = describe(list(probe.values()))
        panels = raw["panels"][arm] = dict(blind={},kink={})
        for (bank,p,gen,seed),v in zip(jobs(),inputs,strict=True):
            rows = panels[bank].setdefault(p,[])
            index = len(rows)
            aa = np.array(v["sequence"])
            k = order[arm][bank][p]["starts"][index]
            t = v["arms"][arm][k]
            ids,bb,atoms,_ = refs[p]
            row = record(aa,t,transfer(bb,atoms,np.array(t["bb"])))
            row.update(index=index,generator=gen,seed=seed,start=k)
            rows.append(row)
        summary["panels"][arm] = {b:describe([z for t in pool.values() for z in t])
                                    for b,pool in panels.items()}
        closest = summary["closest"][arm] = {}
        for p,rows in panels["blind"].items():
            j = score[arm]["blind"][p]["closest_index"]
            closest[p] = dict(index=j,**describe([rows[j]]))
    matched = summary["native"]["living"]["common"]
    summary["gate"] = matched["none"]["missed"]>0 and (
        matched["mixed"]["cleared_cost"]+matched["side"]["cleared_cost"]>0)
    return raw,summary


if __name__=="__main__":
    require(not git("status","--porcelain","--untracked-files=all"),"dirty entry")
    dest = Path(sys.argv[1])
    dest.mkdir(parents=True,exist_ok=False)
    raw,summary = audit()
    save(dest/"audit.json.gz",pack(raw))
    save(dest/"audit-summary.json",encode(summary))
    require(not git("status","--porcelain"),"dirty exit")
    print("Part 1 representation gate",summary["gate"])
