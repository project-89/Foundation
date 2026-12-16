"""Lock sources, isolate the scoring inputs, seal each split, then grade and verify."""
from collections import defaultdict
import gzip
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

import numpy as np

from contact_panel import PANELS, digest, encode, git, jobs, lp100, require
from fit_model import PRIOR, get_inputs, start_choices
from fit_study import manifest as parent_manifest, DOC as PARENT
from funnel_archive import choices
from funnel_ladder import ladder
from funnel_model import ARMS, RULES
from tip_archive import BLIND, HERE, ROOT, INPUT, PROBE_INPUT, PINS, checked, pack, read, save

DOC = ROOT/"docs/audits/proton-funnel"
CONTROLS = dict(blind="49c3459edf12215af9f1b7c76e8d77a5da5e193c131d2aa1fb37cd263b427298",
                probe="f92a7487c6e4ca7d1c4e0bc7c3f1a5c5deeaec1a39b0bbc1c0d17b6998653568",
                **{"side-only":"05703ec6069c67a0ac1842209b5c05e71822b17583725a3e612bd0b6ccf065d5"})


def manifest():
    lock = parent_manifest()
    files = [DOC/"protocol.md", HERE/"ProtonFunnel.lean", HERE/"proton_profile.hpp",
             HERE/"check_exchange_sites.py", HERE/"test_funnel.py", *HERE.glob("funnel_*.*")]
    lock["sources"].update({str(f.relative_to(ROOT)):digest(f.read_bytes()) for f in files})
    lock["joint_controls"] = CONTROLS
    lock["pre_run_bundle_sha256"] = digest(encode(lock["sources"]))
    return lock


def prepare(folder):
    from check_elastic_results import measured
    archive = read(BLIND)
    seq = {job[1]:item["sequence"] for job,item in zip(jobs()[:72],archive["cases"][:72],strict=True)}
    entries,attempts = [],{}
    for pid,n in PANELS["blind"].items():
        bb = measured(pid)[1]
        aa = np.array(seq[pid],np.int32)
        require(len(bb)==len(aa)==n,"sequence")
        rows,attempts[pid] = ladder(aa,bb)
        for row in rows:
            item = dict(sequence=seq[pid],bb=row.pop("bb"))
            entries.append((item,dict(row,pid=pid)))
    order = np.random.Generator(np.random.PCG64(890041)).permutation(len(entries))
    items,labels = zip(*(entries[i] for i in order),strict=True)
    raw = pack(dict(items=items,springs=archive["stiffness"]))
    save(folder/"inputs.json.gz",raw)
    save(folder/"labels.json",encode(dict(labels=labels,attempts=attempts,input_sha256=digest(raw))))
    require(len(items)==144,"incomplete ladder")


def unpack(path):
    return json.loads(gzip.decompress(checked(path)))


def check_split(kind,packet,folder):
    from funnel_contacts import verify
    springs = np.array(read(BLIND)["stiffness"],float)
    if kind=="ladder":
        cases = unpack(folder/"inputs.json.gz")["items"]
        for case,t in zip(cases,packet["initial"],strict=True):
            require(t["bb"]==case["bb"] and abs(t["eq"]-sum(t["terms"].values()))<1.e-8,"offset")
            case["arms"] = dict(living=[t]*3)
    else:
        cases = get_inputs(kind)[:72]
        old = checked(PARENT/(kind+".json.gz"))
        require(digest(old)==CONTROLS[kind],"joint prediction pin")
        controls = json.loads(gzip.decompress(old))["rows"][:72]
    errors = defaultdict(float)
    counts = defaultdict(int)
    drift = 0.
    for index,(case,row) in enumerate(zip(cases,packet["rows"],strict=True)):
        aa = np.array(case["sequence"],np.int32)
        for arm,(rule,_,live) in ARMS.items():
            for k,(t,r) in enumerate(zip(case["arms"]["living"],row[arm],strict=True)):
                if rule<=1 and kind!="ladder":
                    require(r==controls[index][arm.replace("L_","L_joint_")][k],"joint parity")
                    counts["parity"] += 1
                if live:
                    fixed = row[arm.replace("_live","_fixed")][k]
                    require(r["trace"][:3]==fixed["trace"][:3] and r["K"]!=fixed["K"],"CLR control")
                    counts["matched"] += 1
                for key,value in verify(aa,t,r,rule,springs).items():
                    errors[key] = max(errors[key],float(value))
                drift = max(drift,r["drift"])
                counts["endpoints"] += 1
                counts["accepted"] += sum(step[1]>0 for step in r["steps"])
    return dict(counts=dict(counts),max_error=dict(errors),max_drift=drift)


def grade_ladder(folder,packet):
    from check_elastic_results import measured
    from check_twist_results import ca_rmsd
    from funnel_score import summarize, paired
    meta = json.loads(checked(folder/"labels.json"))
    require(meta["input_sha256"]==packet["input_sha256"],"ladder pin")
    refs = {pid:measured(pid)[1] for pid in PANELS["blind"]}
    groups = {pid:{arm:[] for arm in ARMS} for pid in refs}
    for label,t,rows,picks in zip(meta["labels"],packet["initial"],packet["rows"],packet["starts"],strict=True):
        pid = label["pid"]
        before = ca_rmsd(t["bb"],refs[pid])
        require(abs(before-label["goal"])<1.e-6 and abs(before-label["actual"])<1.e-6,"Kabsch vs Horn")
        for arm,k in picks.items():
            r = rows[arm][k]
            groups[pid][arm].append(dict(goal=label["goal"],path=label["path"],before=before,
                after=ca_rmsd(r["bb"],refs[pid]),energy=r["score"],clash=r["clash"],polar=r["polar"],
                initial=t["eq"],internal=r["internal"],start=k))
    save(folder/"endpoints.json",encode(groups))
    results = {}
    for pid,group in groups.items():
        stats = {arm:summarize(rows) for arm,rows in group.items()}
        contrast = {rule:paired(group[f"L_{rule}_live"],group[f"L_{rule}_fixed"]) for rule in RULES}
        rows = group["L_flex_live"]
        ablate = {"without_polar":lambda r:r["energy"]-r["polar"],
                  "polar_only":lambda r:r["polar"],"clash_only":lambda r:r["clash"],
                  "without_clash":lambda r:r["energy"]-r["clash"],
                  "without_background":lambda r:r["energy"]-r["initial"],
                  "without_internal_change":lambda r:r["energy"]-r["internal"],
                  "background":lambda r:r["initial"]}
        diagnostic = {key:summarize([dict(row,energy=f(row)) for row in rows]) for key,f in ablate.items()}
        results[pid] = dict(arms=stats,paired=contrast,diagnostics=diagnostic,
                            attempts=len(meta["attempts"][pid]))
    return results


def run(folder):
    require(not git("status","--porcelain","--untracked-files=all"),"dirty entry")
    folder.mkdir(parents=True,exist_ok=False)
    lock = manifest()
    save(folder/"source.json",encode(lock))

    def predict(kind):
        dest = folder/(kind+".json.gz")
        if kind=="ladder":
            args = [str(folder/"inputs.json.gz")]
            pin = digest(checked(Path(args[0])))
        else:
            args = []
            pin = PRIOR[kind] if kind=="side-only" else PINS[INPUT if kind=="blind" else PROBE_INPUT]
        with TemporaryDirectory(dir=folder) as scratch:
            subprocess.run([sys.executable,str(HERE/"funnel_model.py"),scratch,str(dest),kind,*args],
                           cwd=scratch,check=True)
        packet = unpack(dest)
        require(packet["input_sha256"]==pin,"prediction input")
        for row,picks in zip(packet["rows"],packet["starts"],strict=True):
            require(set(row)==set(ARMS) and picks==start_choices(row),"score selection")
        print(kind,"sealed",digest(checked(dest)),flush=True)
        return packet

    blind = predict("blind")
    seal = folder/"choices.json"
    save(seal,encode(dict(blind_sha256=digest(checked(folder/"blind.json.gz")),choices=choices(blind["rows"]))))
    seal_data = json.loads(checked(seal))
    require(seal_data["blind_sha256"]==digest(checked(folder/"blind.json.gz")),"selection binding")
    blind["choices"] = seal_data["choices"]
    print("blind choices sealed",digest(checked(seal)),flush=True)
    prepare(folder)
    stepped = predict("ladder")
    probe = predict("probe")
    side = predict("side-only")
    lp100.check_inputs()
    from funnel_contacts import rates
    from funnel_archive import grade
    summary = dict(archive=grade(blind,probe),ladder=grade_ladder(folder,stepped),contacts=rates(side),checks={})
    for kind,packet in (("blind",blind),("probe",probe),("side-only",side),("ladder",stepped)):
        summary["checks"][kind] = check_split(kind,packet,folder)
        print(kind,"verified",summary["checks"][kind],flush=True)
    save(folder/"results.json",encode(summary))
    require(not git("status","--porcelain") and manifest()==lock,"dirty exit")


if __name__=="__main__":
    run(Path(sys.argv[1]).resolve())
