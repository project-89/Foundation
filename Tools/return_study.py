"""Register a clean run, seal anonymous scores and structures, then unblind."""
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from contact_panel import digest, encode, git, lp100, require
from funnel_study import manifest as previous
from return_panel import PIN
from tip_archive import HERE, ROOT, checked, save

DOC = ROOT/"docs/audits/collective-return"


def manifest():
    lock = previous()
    files = [DOC/"protocol.md",HERE/"CollectiveReturn.lean",HERE/"test_return_crank.cpp",
             HERE/"test_collective_return.py",*HERE.glob("return_*.*")]
    lock["sources"].update({str(f.relative_to(ROOT)):digest(f.read_bytes()) for f in files})
    lock["spring_sequence_packet"] = PIN
    lock["pre_run_bundle_sha256"] = digest(encode(lock["sources"]))
    return lock


def run(folder):
    require(not git("status","--porcelain","--untracked-files=all"),"dirty entry")
    folder.mkdir(parents=True,exist_ok=False)
    lock = manifest()
    save(folder/"source.json",encode(lock))
    with TemporaryDirectory(dir=folder) as scratch:
        subprocess.run([sys.executable,str(HERE/"return_panel.py"),scratch,str(folder)],
                       cwd=scratch,check=True)
    print("blinded inputs",digest(checked(folder/"inputs.json.gz")),flush=True)
    with TemporaryDirectory(dir=folder) as scratch:
        subprocess.run([sys.executable,str(HERE/"return_worker.py"),scratch,
                        str(folder/"inputs.json.gz"),str(folder)],cwd=scratch,check=True)
    print("predictions and choices sealed",digest(checked(folder/"choices.json.gz")),flush=True)
    lp100.check_inputs()
    from return_grade import grade
    grade(folder)
    print("results",digest(checked(folder/"results.json")),flush=True)
    require(not git("status","--porcelain") and manifest()==lock,"dirty exit")


if __name__=="__main__":
    run(Path(sys.argv[1]).resolve())
