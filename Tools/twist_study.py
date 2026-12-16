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

from bend_model import CPP, FLAGS, HERE
from centered_contact import FACTORS, ROOT, lp100, ref, require
from contact_panel import digest, encode, git, jobs, sidecar
from twist_model import ARMS, STAGES

DOC = ROOT/"docs/audits/coupled-twist"
PREVIOUS = DOC.parent/"elastic-backbone"
OLD_INPUT = PREVIOUS/"torsions.json.gz"
OLD_HASH = "2d33e40aa8a7273c1647c594a3abbe88827e6e0b86df8581e90ce36791329e44"
BLIND = DOC/"input.json.gz"
CAND, PROBE = "candidates.json.gz", "probes.json.gz"
CHOICE, LOCK, SCORE = "selections.json", "source.json", "scores.json"
PROBE_INPUT = "probe-input.json.gz"


def save(path, data):
    with path.open("xb") as f:
        f.write(data)
    path.with_name(path.name+".sha256").write_text(sidecar(path))


def checked(path):
    require(path.with_name(path.name+".sha256").read_text() == sidecar(path), path.name)
    return path.read_bytes()


def split_archive():
    # Used once to prepare the candidate-only file before the lock. In a
    # clean run this is called only after sealing the candidate choices.
    blob = checked(OLD_INPUT)
    require(digest(blob) == OLD_HASH, "archive input")
    old = json.loads(gzip.decompress(blob))
    rows = old["cases"]
    require(len(rows) == 222 and tuple(old["reference_order"])==tuple(ref.PRIMARY_PDBS),
            "archive order")
    require(all(set(r)=={"sequence","torsions"} for r in rows), "geometry fields")
    def packet(group):
        return gzip.compress(encode(dict(stiffness=old["stiffness"],cases=group)),mtime=0)
    return packet(rows[6:]), packet(rows[:6])


def files():
    sources = [BLIND, DOC/"protocol.md", FACTORS, ref.SCRIPT_PATH, Path(lp100.__file__),
               lp100.PATCH, lp100.HERE/"exp_lp100_summary.py"]
    sources += [HERE/f for f in (*CPP, "twist_relax.cpp", "twist_torques.hpp",
        "bend_model.py", "side_rotor.py", "centered_contact.py", "contact_panel.py",
        "pocket_contacts.py", "twist_study.py", "twist_model.py", "twist_grade.py",
        "test_twist_relax.py", "check_twist_results.py", "check_elastic_results.py",
        "check_rotor_readout.py", "rotor_panel.py", "CoupledTwist.lean", "ElasticBend.lean",
        "RotorBondStep.lean")]
    return {str(f.relative_to(ROOT)):digest(f.read_bytes()) for f in sources}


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
    for stage in STAGES:
        out[stage] = {}
        for arm in ARMS:
            d = out[stage][arm] = {"blind":{}, "kink":{}}
            for (bank,p),group in banks.items():
                d[bank][p] = select(group,arm,stage)
    return dict(candidate_sha256=digest(blob), choices=out)


def prediction(folder, source, name, workers):
    with TemporaryDirectory(dir=folder) as work:
        subprocess.run([sys.executable, "-u", str(HERE/"twist_model.py"), str(source),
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
    from twist_grade import grade
    return dict(source_sha256=digest(checked(folder/LOCK)), selection_sha256=digest(choices),
                probe_sha256=digest(probes), summary=grade(*rows,json.loads(choices)["choices"]))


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
    print(summary["parity"],summary["gates"])
    print(sidecar(folder/SCORE))


def generate(folder, workers):
    require(not git("status","--porcelain","--untracked-files=all"), "dirty entry")
    folder.mkdir(parents=True,exist_ok=False)
    commit, inputs = git("rev-parse","HEAD"), files()
    header = dict(commit=commit, inputs=inputs, pre_run_bundle_sha256=digest(encode(inputs)),
                  python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__,
                  compiler=subprocess.check_output(["clang++","--version"],text=True).splitlines()[0],
                  flags=FLAGS, schema="coupled-twist-v1")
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
    verify(folder)
    require(git("rev-parse","HEAD")==commit and not git("status","--porcelain"), "dirty exit")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--prepare",action="store_true")
    group.add_argument("--out",type=Path)
    group.add_argument("--verify",type=Path)
    parser.add_argument("--workers",type=int,default=3)
    a = parser.parse_args()
    if a.prepare:
        save(BLIND,split_archive()[0])
    elif a.out:
        generate(a.out.resolve(),a.workers)
    else:
        verify(a.verify.resolve())
