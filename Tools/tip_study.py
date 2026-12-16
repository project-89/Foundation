"""Run from the locked source revision. Use an ignored, fresh output directory."""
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
from tip_archive import DOC, HERE, INPUT, PROBE_INPUT, ROOT, PINS, cases, checked, pack, save
from tip_model import load, scores
from tip_rank import choices


def bundle():
    files = [DOC/"protocol.md",DOC/"audit-protocol.md",FACTORS,HERE/"HeavyTipDistortion.lean",
             *HERE.glob("tip_*.*"),*HERE.glob("test_tip*.*"),lp100.ref.SCRIPT_PATH,
             Path(lp100.__file__)]
    files += [HERE/name for name in ("contact_panel.py","centered_contact.py","side_rotor.py",
              "twist_study.py","twist_model.py","pocket_contacts.py","bend_model.py",
              "elastic_contacts.hpp","elastic_environment.hpp","elastic_chain.hpp",
              "check_elastic_results.py","check_exchange_sites.py","check_twist_results.py")]
    sha = {str(f.relative_to(ROOT)):digest(f.read_bytes()) for f in files}
    return dict(head=git("rev-parse","HEAD"),sources=sha,pre_run_bundle_sha256=digest(encode(sha)),
                pins={str(p.relative_to(ROOT)):s for p,s in PINS.items()},
                python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,
                compiler=subprocess.check_output(["clang++","--version"],text=True).splitlines()[0])


def run(out):
    require(not git("status","--porcelain","--untracked-files=all"),"dirty entry")
    out.mkdir(parents=True,exist_ok=False)
    src = bundle()
    save(out/"source.json",encode(src))

    def predict(kind):
        target = out/(kind+".json.gz")
        with TemporaryDirectory(dir=out) as scratch:
            subprocess.run([sys.executable,str(HERE/"tip_model.py"),scratch,str(target),kind],
                           cwd=scratch,check=True)
        data = checked(target)
        packet = json.loads(gzip.decompress(data))
        probes = kind=="probe"
        require(packet["input_sha256"]==PINS[PROBE_INPUT if probes else INPUT],"prediction source")
        items = list(cases(probes))
        rows = packet["rows"]
        require(len(items)==len(rows),"case count")
        return items,rows,scores(items,rows),digest(data)

    inputs,rows,values,h = predict("blind")
    save(out/"choices.json",encode(dict(blind_sha256=h,selection=choices(values))))
    sealed = json.loads(checked(out/"choices.json"))
    require(sealed["blind_sha256"]==digest(checked(out/"blind.json.gz")),"choice binding")
    print("Candidate packet and choices sealed",h,digest(checked(out/"choices.json")),flush=True)

    refs,probes,ref_values,probe_sha = predict("probe")
    print("Reference probe packet sealed",probe_sha,flush=True)
    lp100.check_inputs()
    from tip_controls import control_grade, controls
    from tip_grade import report
    secondary = out/"side-only.json.gz"
    with TemporaryDirectory(dir=out) as scratch:
        controls(load(Path(scratch)),secondary,refs)
    raw,summary = report(inputs,rows,refs,probes,values,ref_values,sealed["selection"])
    summary["measured"] = control_grade(secondary)
    save(out/"matched.json.gz",pack(raw))
    save(out/"results.json",encode(summary))
    require(not git("status","--porcelain") and bundle()==src,"dirty exit")
    print("Endpoint checks",summary["checks"],flush=True)


if __name__=="__main__":
    run(Path(sys.argv[1]).resolve())
