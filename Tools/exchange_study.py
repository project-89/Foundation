"""Seal the candidates and all choices before opening probe twists or grading data."""
import argparse
from collections import defaultdict
import gzip
import json
from pathlib import Path
import platform
import subprocess
import sys
from tempfile import TemporaryDirectory

import numpy as np
import scipy

from bend_model import FLAGS, HERE
from centered_contact import ROOT, lp100, ref, require
from contact_panel import digest, encode, git, jobs, sidecar
from twist_study import (BLIND, CAND, PROBE, CHOICE, LOCK, SCORE, PROBE_INPUT,
                         checked, save, split_archive)
from water_study import files as prior_files
from exchange_model import ARMS, STAGES

DOC = ROOT/"docs/audits/hydration-exchange"


def files():
    items = prior_files()
    require(items[str(BLIND.relative_to(ROOT))]==
            "9415deb87967c7ccf33d22120a253c9d3a89796c6a3a905d14d47947ce75f073","blind hash")
    sources = [DOC/"protocol.md"]+[HERE/f for f in (
        "exchange_study.py","exchange_grade.py","exchange_relax.cpp","exchange_geometry.hpp",
        "exchange_model.py","check_exchange_sites.py","test_exchange_geometry.cpp",
        "test_exchange_relax.py","HydrationExchange.lean")]
    items.update({str(f.relative_to(ROOT)):digest(f.read_bytes()) for f in sources})
    return items


def selections(blob):
    # Only final scores and the predetermined grouping are used. Indices are
    # local to each panel. Store every start choice and within-generator pick.
    rows = json.loads(gzip.decompress(blob))["rows"]
    banks = defaultdict(list)
    for (bank,p,gen,_),r in zip(jobs(),rows,strict=True):
        banks[bank,p].append((gen,r))
    def select(group, arm, stage):
        names = [gen for gen,_ in group]
        trials = [r["arms"][arm] for _,r in group]
        picks = [min(range(len(t)),key=lambda i:t[i][stage]) for t in trials]
        scores = [t[i][stage] for t,i in zip(trials,picks,strict=True)]
        members = {g:[i for i,k in enumerate(names) if k==g] for g in dict.fromkeys(names)}
        return dict(starts=picks, scores=scores, order=sorted(range(len(group)),key=scores.__getitem__),
                    group_picks={g:min(ids,key=scores.__getitem__) for g,ids in members.items()})
    out = {}
    for stage in (*STAGES,"shadow"):
        out[stage] = {}
        for arm in (("prior",) if stage=="shadow" else ARMS):
            d = out[stage][arm] = {"blind":{}, "kink":{}}
            for (bank,p),group in banks.items():
                d[bank][p] = select(group,arm,stage)
    return dict(candidate_sha256=digest(blob), choices=out)


def prediction(folder, source, name, workers):
    with TemporaryDirectory(dir=folder) as work:
        subprocess.run([sys.executable, "-u", str(HERE/"exchange_model.py"), str(source),
                        str(folder/name), work, str(workers)], cwd=work, check=True)
    return checked(folder/name)


def compute(folder):
    candidates, probes = checked(folder/CAND), checked(folder/PROBE)
    choices = checked(folder/CHOICE)
    require(encode(selections(candidates))==choices, "blind selection replay")
    x, y = split_archive()
    require(checked(BLIND)==x and checked(folder/PROBE_INPUT)==y, "archive split")
    rows = []
    for raw, payload in ((candidates,x),(probes,y)):
        z = json.loads(gzip.decompress(raw))
        require(z["input_sha256"] == digest(payload), "worker receipt")
        for guess,r in zip(z["rows"],json.loads(gzip.decompress(payload))["cases"],strict=True):
            require(guess["torsion_sha256"]==digest(np.asarray(r["torsions"],float).tobytes()),
                    "torsion order")
        rows.append(z["rows"])
    # The first access to measured-coordinate files is in this grading phase.
    lp100.check_inputs()
    from exchange_grade import grade
    cases = [r for blob in (x,y) for r in json.loads(gzip.decompress(blob))["cases"]]
    return dict(source_sha256=digest(checked(folder/LOCK)), selection_sha256=digest(choices),
                probe_sha256=digest(probes), summary=grade(*rows,json.loads(choices)["choices"],cases))


def verify(folder):
    h = json.loads(checked(folder/LOCK))
    require(h["inputs"]==files() and h["pre_run_bundle_sha256"]==digest(encode(files())),
            "manifest")
    for f,s in h["inputs"].items():
        require(digest(subprocess.check_output(["git","show",h["commit"]+":"+f],cwd=ROOT))==s,f)
    result = compute(folder)
    require(checked(folder/SCORE)==encode(result), "score recomputation")
    from check_twist_results import readout
    def compare(a,b):
        if isinstance(a,dict):
            for k,v in a.items():
                compare(v,b[k])
        elif a is None or b is None:
            require(a is b,"undefined agreement")
        else:
            require(abs(a-b)<1.e-8,("independent measurement",a,b))
    summary = result["summary"]
    compare(readout(folder),summary)
    print("Independent quaternion readout and exact regrade passed.")
    print(h["commit"],h["pre_run_bundle_sha256"])
    print(summary["parity"])
    print(sidecar(folder/SCORE))


def generate(folder, workers):
    require(not git("status","--porcelain","--untracked-files=all"), "dirty entry")
    folder.mkdir(parents=True,exist_ok=False)
    commit, inputs = git("rev-parse","HEAD"), files()
    header = dict(commit=commit, inputs=inputs, pre_run_bundle_sha256=digest(encode(inputs)),
                  python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__,
                  compiler=subprocess.check_output(["clang++","--version"],text=True).splitlines()[0],
                  flags=FLAGS, schema="hydration-exchange-v1")
    save(folder/LOCK,encode(header))
    checked(BLIND)
    candidates = prediction(folder,BLIND,CAND,workers)
    save(folder/CHOICE,encode(selections(candidates)))
    print("All candidate selections sealed.", sidecar(folder/CHOICE), flush=True)
    require(json.loads(checked(folder/CHOICE))["candidate_sha256"]==digest(candidates),"seal")
    candidate_input, probes = split_archive()
    require(candidate_input==checked(BLIND),"input extraction")
    save(folder/PROBE_INPUT,probes)
    prediction(folder,folder/PROBE_INPUT,PROBE,workers)
    save(folder/SCORE,encode(compute(folder)))
    print(sidecar(folder/SCORE),flush=True)
    require(git("rev-parse","HEAD")==commit and not git("status","--porcelain"), "dirty exit")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--out",type=Path)
    group.add_argument("--verify",type=Path)
    parser.add_argument("--workers",type=int,default=3)
    a = parser.parse_args()
    if a.out:
        generate(a.out.resolve(),a.workers)
    else:
        verify(a.verify.resolve())
