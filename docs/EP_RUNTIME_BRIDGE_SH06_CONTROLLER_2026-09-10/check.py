"""Reuse the immutable bounded authoring instrument; new controller owner only."""
import hashlib
import importlib.util
from pathlib import Path

BASE = Path(__file__).resolve().parent
PREVIOUS = BASE.parent / 'EP_RUNTIME_BRIDGE_SH06_EXECUTABLE_2026-09-10'
if hashlib.sha256((PREVIOUS / 'check.py').read_bytes()).hexdigest() != \
        'bbc9439d6cf5e86ffc31a6605510e642627f575921c4f8634950c04bc4ff2192':
    raise RuntimeError('Closed bounded driver changed before import')
spec = importlib.util.spec_from_file_location('closed_sh06_driver', PREVIOUS / 'check.py')
driver = importlib.util.module_from_spec(spec)
spec.loader.exec_module(driver)
driver.BASE = BASE
driver.ATTEMPT = BASE / 'attempt'
driver.BUILD = driver.ATTEMPT / 'lib'
driver.CACHE = PREVIOUS / 'attempt/lib'
driver.OWNER = Path('Foundation/Rung0_Substrate/ExecutableAssociationController.lean')
driver.FROZEN = ['CONTRACT.md', 'check.py', 'axiom_audit.lean', 'diagnostics.lean',
                 '.gitignore', 'CONTRACT_REVIEW.md', 'CONTRACT_CORRECTION.md',
                 'CONTRACT_RECHECK.md']


def overlay(source, target, relative=Path()):
    target.mkdir(parents=True, exist_ok=True)
    for p in source.iterdir():
        r = relative / p.name
        if r.name.startswith('ExecutableAssociationController.'):
            continue
        if r in driver.OWNER.parents:
            overlay(p, target / p.name, r)
        elif not (target / p.name).exists() and not (target / p.name).is_symlink():
            (target / p.name).symlink_to(p, target_is_directory=p.is_dir())


driver.overlay = overlay

if __name__ == '__main__':
    pinned = {
        PREVIOUS / 'attempt/lib/Foundation/Rung0_Substrate/ExecutableAssociationKernel.olean':
            '39e575f3656d4b497d02962d028f87cd7a3c404ba4a4d7467cafd7330e242d91',
    }
    for path, digest in pinned.items():
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise RuntimeError('Closed kernel compiled input changed')
    driver.main()
