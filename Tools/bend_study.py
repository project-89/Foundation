"""Clean-source experiment with an explicit torsion-only process boundary."""
import argparse
import gzip
import json
import math
from pathlib import Path
import platform
import subprocess
import sys
from tempfile import TemporaryDirectory

import numpy as np
import scipy

from bend_model import CPP, FLAGS
from bend_springs import BASIS, qm
from centered_contact import ROOT, require
from contact_panel import digest, encode, git, sidecar
from living_side_rotor import ANSWER_HASH
from pocket_study import inputs as prior_inputs, DOC as PRIOR, checked, save
from rotor_panel import PREVIOUS, PIDS, read_backbone, permitted_cases

DOC = ROOT/"docs/audits/elastic-backbone"
INPUT, PRED, SCORE, SPRINGS = "torsions.json.gz", "predictions.json.gz", "scores.json", "springs.json"


def manifest():
    root = ROOT/"Tools"
    files = [DOC/"protocol.md", BASIS, Path(qm.__file__).resolve(),
             *(root/n for n in (*CPP, "ElasticBend.lean", "bend_springs.py", "bend_model.py",
                                 "bend_grade.py", "bend_study.py", "test_elastic_relax.py",
                                 "check_elastic_results.py", "pocket_study.py"))]
    old = PRIOR/PRED
    name = str(old.relative_to(ROOT))
    return {**prior_inputs(), **{str(f.relative_to(ROOT)): digest(f.read_bytes()) for f in files},
            name: "ba1cb51ea9c590bec960d2b8a007633cdeeab01ca73b91139173e800cf2d38ec"}


def cases():
    # This extraction process reads the four backbone atoms only. The numerical
    # worker does not receive Cartesian coordinates or measured bend values.
    source = {p: read_backbone(p) for p in PIDS}
    def item(p, x):
        return dict(sequence=source[p][0].tolist(), torsions=x.tolist())
    rows = [item(p, source[p][3]) for p in PIDS]
    rows += [item(p,x) for p,x in permitted_cases()]
    require(len(rows) == 222, "fixed panel")
    return rows


def compute(folder):
    blob = checked(folder/PRED)
    raw = json.loads(gzip.decompress(blob))
    require(digest((PREVIOUS/"axis.json").read_bytes()) == ANSWER_HASH, "angular archive")
    require(digest((PRIOR/PRED).read_bytes()) ==
            raw["header"]["inputs"][str((PRIOR/PRED).relative_to(ROOT))], "prior predictions")
    from bend_grade import grade
    return dict(prediction_sha256=digest(blob), summary=grade(raw))


def generate(folder, workers):
    require(not git("status","--porcelain","--untracked-files=all"), "dirty entry")
    commit, files = git("rev-parse","HEAD"), manifest()
    folder.mkdir(parents=True,exist_ok=False)
    springs = folder/SPRINGS
    subprocess.run([sys.executable, str(ROOT/"Tools/bend_springs.py"),str(springs)],check=True)
    (folder/(SPRINGS+".sha256")).write_text(sidecar(springs))
    header = dict(commit=commit, inputs=files, pre_run_bundle_sha256=digest(encode(files)),
                  python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__,
                  compiler=subprocess.check_output(["clang++","--version"],text=True).splitlines()[0],
                  flags=FLAGS, schema="elastic-bend-v1", springs_sha256=digest(checked(springs)))
    payload = dict(header=header, stiffness=json.loads(checked(springs))["stiffness"],
                   reference_order=list(PIDS), cases=cases())
    save(folder/INPUT, gzip.compress(encode(payload),mtime=0))
    with TemporaryDirectory(dir=folder,prefix="kernels-") as work:
        subprocess.run([sys.executable,"-u",str(ROOT/"Tools/bend_model.py"),
                        str(folder/INPUT),work,str(workers)],cwd=work,check=True)
    save(folder/SCORE,encode(compute(folder)))
    require(git("rev-parse","HEAD") == commit and not git("status","--porcelain"), "dirty exit")
    verify(folder)


def compare(probe, data):
    if isinstance(probe, dict):
        for k, value in probe.items():
            compare(value,data[k])
    elif probe is None or data is None:
        require(probe is data, "undefined correlation")
    else:
        require(math.isclose(probe,data,rel_tol=0,abs_tol=1e-8), "independent arithmetic")


def verify(folder):
    inp = checked(folder/INPUT)
    payload = json.loads(gzip.decompress(inp))
    h = payload["header"]
    require(h["inputs"] == manifest() and digest(encode(h["inputs"])) == h["pre_run_bundle_sha256"],
            "source bundle")
    for name, value in h["inputs"].items():
        require(digest(subprocess.check_output(["git","show",h["commit"]+":"+name],cwd=ROOT))
                == value, name)
    spring = checked(folder/SPRINGS)
    require(h["springs_sha256"] == digest(spring) and payload["stiffness"] ==
            json.loads(spring)["stiffness"], "spring constants")
    require(payload["cases"] == cases() and payload["reference_order"] == list(PIDS), "extraction")
    raw = json.loads(gzip.decompress(checked(folder/PRED)))
    require(raw["header"] == h and raw["input_sha256"] == digest(inp), "worker inputs")
    del raw
    result = compute(folder)
    require(encode(result) == checked(folder/SCORE), "exact grade recomputation")
    from check_elastic_results import readout
    compare(readout(folder), result["summary"])
    print("Source hashes, scores and independent measurements agree.")
    print(h["commit"],h["pre_run_bundle_sha256"])
    print(result["summary"]["parity"],result["summary"]["gates"])
    print(sidecar(folder/SCORE))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--out",type=Path)
    group.add_argument("--verify",type=Path)
    parser.add_argument("--workers",type=int,default=3)
    args = parser.parse_args()
    if args.out:
        generate(args.out.resolve(),args.workers)
    else:
        verify(args.verify.resolve())
