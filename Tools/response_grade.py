"""Unblind after the prediction seal, reconstruct controls and grade all arms."""
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
import ctypes as ct
from math import fsum
from pathlib import Path
from statistics import fmean
from tempfile import TemporaryDirectory

import numpy as np

from bend_model import properties
from check_collective_return import read
from check_elastic_results import measured
from check_twist_results import ca_rmsd
from contact_panel import digest, encode, require
from fit_model import start_choices
from funnel_ladder import _rmsd
from funnel_model import initialize, library
from response_verify import moves, verify
from response_worker import ARMS
from return_grade import difference, rank
from return_study import DOC as OLD
from tip_archive import checked, pack, save


def fingerprint(row,old):
    """All fields in the earlier trajectories, including unselected restarts."""
    common = {k:row[k] for k in ("initial","neutral")}
    for m in ("single","block"):
        for law in ("fixed","live"):
            name = f"{m}_{law}"
            key = name if old else f"{m}_held_{law}_full"
            common[name] = [row["starts"][key],
                [{k:v for k,v in r.items() if k not in ("solvent","shell")}
                 for r in row["arms"][key]]]
    return digest(encode(common))


def prior(pins,labels,inputs):
    book = {}
    for source,(_,_,pin) in pins.items():
        root = OLD if source=="original" else OLD/"reserve"
        require(digest(checked(root/"choices.json.gz"))==pin,"prior decision hash")
        packet = read(root/"choices.json.gz")
        require(packet["input_sha256"]==pins[source][0],"prior inputs")
        for j,sha in enumerate(packet["shards"]):
            file = root/f"trajectories-{j}.json.gz"
            require(digest(checked(file))==sha,"prior trajectory hash")
            for i,row in enumerate(read(file)):
                book[source,j+i*4] = fingerprint(row,True)
    groups = defaultdict(list)
    for pair in inputs["fixtures"]:
        i,j = sorted(pair,key=lambda k:labels[k]["band"]=="far")
        require(labels[i]["pid"]==labels[j]["pid"] and
                (labels[i]["band"],labels[j]["band"])==("near","far"),"fixture")
        groups[labels[i]["pid"]].append((i,j))
    require(sorted(i for pair in inputs["fixtures"] for i in pair)==list(range(144)) and
            {pid:len(rows) for pid,rows in groups.items()}==dict.fromkeys(("1vii","1crn","1pgb"),24),
            "all matched fixtures")
    return [book["original" if z["pid"]=="1vii" else "reserve",z["old"]] for z in labels],groups


def check_case(item,label,row,ref,springs,lib,errors):
    def record(**values):
        for key,v in values.items():
            require(np.isfinite(v) and abs(v)<1.e-6,key)
            errors[key] = max(errors[key],float(abs(v)))

    aa = np.array(item["sequence"],np.int32)
    data = properties(aa)
    t = row["initial"]
    require(item["bb"]==t["bb"] and set(row["arms"])==set(ARMS) and
            row["starts"]==start_choices(row["arms"]),"initial state and start choices")
    before = ca_rmsd(t["bb"],ref)
    record(input_rmsd=before-label["rmsd"])
    neutral = row["neutral"]
    require(neutral["state"]==label["state"] and neutral["bb"]==item["bb"],"matched state")
    cached = {}
    def rebuild(frame):
        key = frame.tobytes()
        if key not in cached:
            check = initialize(lib,aa,data,springs,frame)
            cached[key] = (np.array([s[2] for s in check["sites"]]),
                           np.array([check["terms"][k]-t["terms"][k] for k in ("burial","shielded")]))
        return cached[key]

    entries = {}
    for arm,(mode,water,law,penalty) in ARMS.items():
        trials = row["arms"][arm]
        pick = row["starts"][arm]
        for k,r in enumerate(trials):
            record(**verify(aa,t,r,arm,springs))
            fixed = row["arms"][f"{mode}_{water}_fixed_{penalty}"][k]
            if law=="live":
                require(r["trace"][:3]==fixed["trace"][:3] and r["K"]!=fixed["K"],"CLR pairing")
            shared = row["arms"][f"block_held_{law}_{penalty}"][k]
            require(r["trace"][:11]==shared["trace"][:11],"shared history until first proposal")
            # Use the prior initializer independently at all endpoints and at
            # all intermediate geometries contributing to the movement counts.
            for step in (range(4) if k==pick else (3,)):
                frame = np.asarray(r["moves"][step][12:]).reshape(len(aa),4,3)
                b,offsets = rebuild(frame)
                record(exposure=max(abs(b-r["shell"]["exposure"][step])),
                       hydrophobic=max(abs(offsets-r["shell"]["offsets"][step])))
        r = trials[pick]
        path = moves(t,r,arm,ref)
        end = _rmsd(np.asarray([v["bb"] for v in trials]),ref)
        record(distance=path[-1]["after"]-end[pick])
        entries[arm] = dict(start=pick,score=r["score"],delta=path[-1]["after"]-before,
                            travel=ca_rmsd(r["bb"],np.array(t["bb"])),all_delta=(end-before).tolist(),
                            moves=path)
    return dict(pid=label["pid"],band=label["band"],before=before,arms=entries,
                neutral=dict(full=neutral["score"],omit=neutral["score"]-neutral["polar"]))


def shard(args):
    folder,j,binary,expected = args
    inputs,labels = (read(folder/(k+".json.gz")) for k in ("inputs","labels"))
    lib = ct.CDLL(str(binary))
    lib.funnel_offset.argtypes = [ct.c_int]+[ct.c_void_p]*6
    lib.funnel_offset.restype = ct.c_int
    refs = {p:measured(p)[1] for p in ("1vii","1crn","1pgb")}
    errors = defaultdict(float)
    cases = {}
    rows = read(folder/f"trajectories-{j}.json.gz")
    for k,row in enumerate(rows):
        i = j+4*k
        label = labels["cases"][i]
        require(fingerprint(row,False)==expected[i],f"parent parity {i}")
        cases[i] = check_case(inputs["items"][i],label,row,refs[label["pid"]],
                              np.array(inputs["springs"]),lib,errors)
        if (k+1)%12==0:
            print("checked shard",j,k+1,flush=True)
    return cases,errors


def counts(rows):
    accepted = [m for r in rows for m in r["moves"] if m["moved"]]
    def scan(motions):
        lost = lambda k:sum(m["cost_changes"][k]>=-1.e-10 for m in motions)
        return dict(n=len(motions),fails_held=lost("held"),fails_local=lost("local"),
                    fails_fresh=lost("fresh"),terms={k:fsum(m["terms"][k] for m in motions)
                    for k in ("clash","internal","burial","shielded","polar","lag")})
    by = {d:scan([m for m in accepted if m["direction"]==d]) for d in ("inward","outward","tie")}
    return dict(accepted=len(accepted),rejected=4*len(rows)-len(accepted),audit=by,
                **{k:v["n"] for k,v in by.items()})


def summarize(pairs,cases):
    def rank_by(value):
        return rank([value(cases[j])-value(cases[i]) for i,j in pairs])
    neutral = {key:rank_by(lambda c:c["neutral"][key]) for key in ("full","omit")}
    arms,contrasts,gates = {},{},{}
    for arm in ARMS:
        rows = [cases[i]["arms"][arm] for i,_ in pairs]
        arms[arm] = dict(shift=difference([r["delta"] for r in rows]),moves=counts(rows),
                         travel=fmean(r["travel"] for r in rows),
                         rank=rank_by(lambda c:c["arms"][arm]["score"]))

    def directional(x):
        return x["mean"]<0 and x["median"]<0 and x["closer"]>x["n"]/2

    for a,(mode,water,law,penalty) in ARMS.items():
        if water!="fresh":
            continue
        def contrast(b):
            both = [(cases[i]["arms"][a],cases[i]["arms"][b]) for i,_ in pairs]
            chosen = difference([u["delta"]-v["delta"] for u,v in both])
            common = difference([x-y for u,v in both for x,y in zip(u["all_delta"],v["all_delta"],strict=True)])
            contrasts[a+"_vs_"+b] = dict(selected=chosen,common=common,
                same_start=sum(u["start"]==v["start"] for u,v in both))
            return directional(chosen)
        held = a.replace("_fresh_","_held_")
        z = arms[a]
        m,h = z["moves"],arms[held]["moves"]
        better = contrast(held)
        wins = z["rank"]["accuracy"]
        rules = dict(reduction=m["outward"]<h["outward"] and m["inward"]>=h["inward"] and
                       m["outward"]*h["accepted"]<h["outward"]*m["accepted"],
                     restoration=z["shift"]["mean"]<=-.10 and directional(z["shift"]) and better,
                     recognition=wins>max(.5,arms[held]["rank"]["accuracy"]))
        if law=="live":
            fixed = a.replace("_live_","_fixed_")
            rules["living_edge"] = contrast(fixed) and wins>arms[fixed]["rank"]["accuracy"]
        if mode=="block":
            contrast(a.replace("block_","single_"))
        gates[a] = rules
    return dict(neutral=neutral,arms=arms,contrasts=contrasts,gates=gates)


def grade(folder,pins):
    packet = read(folder/"choices.json.gz")
    require(len(packet["shards"])==4,"shard count")
    for j,sha in enumerate(packet["shards"]):
        require(digest(checked(folder/f"trajectories-{j}.json.gz"))==sha,"trajectory seal")
    inputs,labels = (read(folder/(k+".json.gz")) for k in ("inputs","labels"))
    require(packet["input_sha256"]==labels["input_sha256"]==digest(checked(folder/"inputs.json.gz")),
            "input seal")
    expected,groups = prior(pins,labels["cases"],inputs)
    errors,rows = defaultdict(float),{}
    with TemporaryDirectory(dir=folder) as scratch, ProcessPoolExecutor(4) as pool:
        binary = library(Path(scratch))._name
        work = [(folder,j,binary,expected) for j in range(4)]
        for records,checks in pool.map(shard,work):
            rows.update(records)
            for k,v in checks.items():
                errors[k] = max(errors[k],v)
    cases = [rows[i] for i in range(len(inputs["items"]))]
    for arm in (*ARMS,"neutral"):
        def score(i):
            return cases[i]["neutral"]["full"] if arm=="neutral" else cases[i]["arms"][arm]["score"]
        require(packet["choices"][arm]==[min(pair,key=score) for pair in inputs["fixtures"]],"choices")
    save(folder/"graded.json.gz",pack(dict(cases=cases,pairs=groups)))
    targets = {k:summarize(p,cases) for k,p in groups.items()}
    totals = {}
    for arm in ARMS:
        z = Counter()
        for t in targets.values():
            z.update({k:v for k,v in t["arms"][arm]["moves"].items() if k!="audit"})
        totals[arm] = dict(z)
    shared = {a:{g:all(t["gates"][a][g] for t in targets.values()) for g in row}
              for a,row in targets["1vii"]["gates"].items()}
    save(folder/"results.json",encode(dict(targets=targets,shared=shared,pooled_moves=totals,
        counts=dict(cases=len(cases),trials=len(cases)*len(ARMS)*3),errors=dict(errors))))
