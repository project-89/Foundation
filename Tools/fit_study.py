"""Lock predictions and selections by split before reference access or grading."""
import gzip
import json
from pathlib import Path
import platform
import subprocess
import sys
from tempfile import TemporaryDirectory

import numpy as np
import scipy

from centered_contact import FACTORS
from contact_panel import digest, encode, git, lp100, require
from fit_model import ARMS, PROXY, PRIOR, start_choices
from tip_archive import HERE, ROOT, INPUT, PROBE_INPUT, PINS, checked, save
from tip_rank import choices

DOC = ROOT/"docs/audits/joint-fit"


def manifest():
    files = [DOC/"protocol.md",FACTORS,lp100.ref.SCRIPT_PATH,Path(lp100.__file__),
             HERE/"JointAccommodation.lean"]
    for pattern in ("fit_*.*","test_fit*.*","tip_*.*","elastic_*.hpp","water_*.hpp"):
        files.extend(HERE.glob(pattern))
    files.extend(HERE/f for f in ("water_relax.cpp","twist_relax.cpp","twist_torques.hpp",
                                  "elastic_relax.cpp","centered_contact.py","side_rotor.py",
                                  "bend_model.py","check_twist_results.py","check_elastic_results.py",
                                  "twist_model.py","twist_study.py","contact_panel.py","pocket_contacts.py"))
    sha = {str(f.relative_to(ROOT)):digest(f.read_bytes()) for f in files}
    return dict(head=git("rev-parse","HEAD"),sources=sha,pre_run_bundle_sha256=digest(encode(sha)),
                pins={str(p.relative_to(ROOT)):v for p,v in PINS.items()},controls=PRIOR,
                python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,
                compiler=subprocess.check_output(["clang++","--version"],text=True).splitlines()[0])


def selections(blind):
    return choices({arm:[[r["score"] for r in row[arm]] for row in blind["rows"]]
                    for arm in (*ARMS,*PROXY)})


def run(folder):
    require(not git("status","--porcelain","--untracked-files=all"),"dirty entry")
    folder.mkdir(parents=True,exist_ok=False)
    lock = manifest()
    save(folder/"source.json",encode(lock))

    def predict(kind):
        dest = folder/(kind+".json.gz")
        with TemporaryDirectory(dir=folder) as scratch:
            subprocess.run([sys.executable,str(HERE/"fit_model.py"),scratch,str(dest),kind],
                           cwd=scratch,check=True)
        raw = checked(dest)
        packet = json.loads(gzip.decompress(raw))
        pin = PRIOR[kind] if kind=="side-only" else PINS[INPUT if kind=="blind" else PROBE_INPUT]
        require(packet["input_sha256"]==pin,"split")
        for row,picks in zip(packet["rows"],packet["starts"],strict=True):
            for arm,index in start_choices({k:v for k,v in row.items() if k!="gate_only"}).items():
                require(index==picks[arm],"start selection")
        print(kind,"sealed",digest(raw),flush=True)
        return packet

    blind = predict("blind")
    seal = folder/"choices.json"
    save(seal,encode(dict(blind_sha256=digest(checked(folder/"blind.json.gz")),arms=selections(blind))))
    frozen = json.loads(checked(seal))
    require(frozen["blind_sha256"]==digest(checked(folder/"blind.json.gz")) and
            frozen["arms"]==selections(blind),"selection binding")
    print("choices sealed",digest(checked(seal)),flush=True)
    probes = predict("probe")
    side = predict("side-only")
    lp100.check_inputs()
    from fit_grade import check_split, measured_rates, rank
    checks = {}
    for kind,packet in (("blind",blind),("probe",probes),("side-only",side)):
        checks[kind] = check_split(kind,packet)
        print(kind,"verified",checks[kind],flush=True)
    summary = rank(blind["rows"],frozen["arms"],probes)
    summary.update(measured_rates(side),checks=checks)
    save(folder/"results.json",encode(summary))
    require(not git("status","--porcelain") and manifest()==lock,"dirty exit")


if __name__=="__main__":
    run(Path(sys.argv[1]).resolve())
