"""Independent coarse and heavy-atom observations. One budget per original polar group."""
from collections import defaultdict

import numpy as np
from scipy.spatial import cKDTree

from centered_contact import ref, require, rise
from side_rotor import unit
from pocket_contacts import ACCEPT, DONOR, TIP
from tip_coarse import pose

BB = ("N","CA","C","O")
RAD = dict(C=1.70,O=1.52,N=1.55,S=1.80)
# name, outward-vector origin(s), donor, acceptor, ionic sign.
SITES = {
    "D":[("OD1","CG",0,1,-1),("OD2","CG",0,1,-1)],
    "E":[("OE1","CD",0,1,-1),("OE2","CD",0,1,-1)],
    "H":[("ND1","CG CE1",1,1,0),("NE2","CD2 CE1",1,1,0)],
    "K":[("NZ","CE",1,0,1)],
    "N":[("OD1","CG",0,1,0),("ND2","CG",1,0,0)],
    "Q":[("OE1","CD",0,1,0),("NE2","CD",1,0,0)],
    "R":[("NE","CD CZ",1,0,1),("NH1","CZ",1,0,1),("NH2","CZ",1,0,1)],
    "S":[("OG","CB",1,1,0)], "T":[("OG1","CB",1,1,0)],
    "W":[("NE1","CD1 CE2",1,0,0)],"Y":[("OH","CZ",1,1,0)]}


def hgroup(slot):
    return 5 if slot>=5 else slot


def classify(aa,t,atoms=None):
    """Apply the same directional and ionic screens to either representation."""
    x = pose(aa,t)
    columns = []
    for i,a in enumerate(aa):
        code = ref.AA_LIST[a]
        if i and code!="P":
            columns.append((i,4,"N",x[i,0],x[i,4]-x[i,0],1,0,0))
        columns.append((i,3,"O",x[i,3],x[i,3]-x[i,2],0,1,0))
        if atoms is not None:
            side = atoms[i]
            if "OXT" in side:
                columns.append((i,3,"OXT",side["OXT"],side["OXT"]-x[i,2],0,1,0))
            for label,anchor,d,f,q in SITES.get(code,()):
                origin = np.mean([side[s] for s in anchor.split()],axis=0)
                columns.append((i,5,label,side[label],side[label]-origin,d,f,q))
        elif code in SITES:
            k,b = (7,6) if TIP[a] else (5,1)
            columns.append((i,5,"TIP" if k==7 else "SC",x[i,k],x[i,k]-x[i,b],
                            DONOR[a],ACCEPT[a],SITES[code][0][-1]))
    ids,slot,name,pos,ray,don,acc,chg = (np.asarray(v) for v in zip(*columns))
    ray = unit(ray)
    left,right = cKDTree(pos).query_pairs(4.,output_type="ndarray").T
    mask = (abs(ids[right]-ids[left])>=3)&((don[left]*acc[right]+acc[left]*don[right])>0)
    a,b = left[mask],right[mask]
    d = pos[b]-pos[a]
    dist = np.linalg.norm(d,axis=1)
    u = d/np.maximum(dist[:,None],1.e-12)
    ca,cb = (ray[a]*u).sum(axis=1),-(ray[b]*u).sum(axis=1)
    radial = rise(dist,2.4,2.65)
    hb = radial*(1.-rise(dist,3.15,3.5))*rise(ca,0.,.35)*rise(cb,0.,.35)
    salt = radial*(1.-rise(dist,3.5,4.))*(chg[a]*chg[b]<0)
    hits = defaultdict(list)
    best = defaultdict(float)
    for k in np.nonzero(np.maximum(hb,salt)>0.)[0]:
        l,r = a[k],b[k]
        g,f = (int(ids[l]),int(slot[l])),(int(ids[r]),int(slot[r]))
        strength = min(1.,float(max(hb[k],salt[k])))
        best[g,f] = max(best[g,f],strength)
        for v,w,i,j in ((g,f,l,r),(f,g,r,l)):
            hits[v].append([*w,str(name[i]),str(name[j]),float(dist[k]),int(hb[k]>0),
                            int(salt[k]>0),strength])
    remaining = defaultdict(lambda:1.)
    for (g,f),h in sorted(best.items()):
        remaining[g] *= 1.-h
        remaining[f] *= 1.-h
    return dict(hits),{g:1.-u for g,u in remaining.items()}


def heavy_clashes(bb,atoms,bridges=()):
    """Rebuild positive heavy atom exclusion terms, with inherited backbone convention."""
    records = []
    for i,sites in enumerate(atoms):
        for k,name in enumerate(BB):
            records.append((i,k,name,bb[i,k],(1.48,1.72,1.62,1.38)[k]))
        for name,r in sites.items():
            records.append((i,3 if name=="OXT" else 5,name,r,RAD[name[0]]))
    ids,slots,names,x,r = (np.asarray(v) for v in zip(*records))
    a,b = cKDTree(x).query_pairs(3.61,output_type="ndarray").T
    k = np.flatnonzero(ids[a]<ids[b])
    a,b = a[k],b[k]
    i,j = ids[a],ids[b]
    p,q = slots[a],slots[b]
    near = j==i+1
    cut = r[a]+r[b]
    cut[near] *= .78
    cut[near&(((p>=2)&(p<=3)&(q<=1))|((p==1)&(q==0)))] = 0.
    cut[(j>=i+3)&(((p==0)&(q==3))|((p==3)&(q==0)))] = 2.65
    for h,l in bridges:
        pair = (i==h)&(j==l)
        covalent = ((names[a]=="SG")&np.isin(names[b],["SG","CB"]))|((names[a]=="CB")&(names[b]=="SG"))
        cut[pair&covalent] = 0.
    dist = np.linalg.norm(x[b]-x[a],axis=1)
    return [[int(i[m]),int(p[m]),int(j[m]),int(q[m]),float(dist[m]),float(cut[m]),
             float(18.*(1.-dist[m]/cut[m])**4),str(names[a[m]]),str(names[b[m]])]
            for m in np.flatnonzero(dist<cut)]


def block(row):
    return (row[0],hgroup(row[1]),row[2],hgroup(row[3]))


def compare_clashes(old,new):
    """A split coarse site is cleared only when its entire corresponding side is clear."""
    depth = defaultdict(float)
    for r in new:
        depth[block(r)] = max(depth[block(r)],r[5]-r[4])
    held = set(map(block,old))
    parts = {}
    for key in ("bb","mixed","side"):
        rows = [r for r in old if ("bb","mixed","side")[(r[1]>=5)+(r[3]>=5)]==key]
        clear = [r for r in rows if depth[block(r)]==0.]
        deep = [r for r in rows if r[5]-r[4]>=.4]
        parts[key] = dict(n=len(rows),cost=sum(r[6] for r in rows),
                          clear=len(clear),cleared_cost=sum(r[6] for r in clear),
                          deep=len(deep),deep_clear=sum(depth[block(r)]<.4 for r in deep))
    parts.update(new_count=len(new),new_energy=sum(r[6] for r in new),
                 new_only_cost=sum(r[6] for r in new if block(r) not in held))
    return parts
