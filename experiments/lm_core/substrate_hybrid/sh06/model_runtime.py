"""Closed inventory verifier for the separately provisioned dedicated runtime.

Never installs packages, downloads files or substitutes a missing checkpoint.
The ordinary shared research Python/NumPy environment is not mutated.
"""
import hashlib
import json
import os
from pathlib import Path
import stat
import subprocess

from .adapter import verify_files
from . import wire

RELATIVE = 'foundation-coordination-v1/research-runtime-v1/toolchains/sh06-frozen-transformer-v1'


def inventory(directory):
    directory = Path(directory)
    rows = []
    for path in sorted(directory.rglob('*')):
        relative = path.relative_to(directory).as_posix()
        info = path.lstat()
        if stat.S_ISDIR(info.st_mode):
            continue
        if stat.S_ISLNK(info.st_mode):
            rows.append({'path': relative, 'type': 'symlink', 'target': os.readlink(path)})
        elif stat.S_ISREG(info.st_mode) and info.st_nlink == 1:
            digest = hashlib.sha256()
            with path.open('rb') as stream:
                for chunk in iter(lambda: stream.read(1024*1024), b''):
                    digest.update(chunk)
            rows.append({'path': relative, 'type': 'regular', 'bytes': info.st_size,
                         'sha256': digest.hexdigest()})
        else:
            raise ValueError('nonordinary linked runtime artifact: ' + relative)
    return rows


def locate(root, lock):
    common = Path(subprocess.check_output(['git', 'rev-parse', '--path-format=absolute', '--git-common-dir'],
                                         cwd=root, text=True).strip())
    directory = common/RELATIVE
    if directory.is_symlink() or not directory.is_dir():
        raise ValueError('dedicated model runtime is absent')
    raw = (directory/'inventory.json').read_bytes()
    if len(raw) != lock['inventory_bytes'] or hashlib.sha256(raw).hexdigest() != lock['inventory_sha256']:
        raise ValueError('dedicated runtime inventory identity drift')
    frozen = json.loads(raw)
    if wire.stable(frozen) != raw or inventory(directory/'venv') != frozen['venv']:
        raise ValueError('actual runtime files differ from frozen inventory')
    python = directory/'venv/bin/python'
    if hashlib.sha256(python.read_bytes()).hexdigest() != lock['python_sha256']:
        raise ValueError('model Python binary changed')
    model_lock = json.loads((Path(__file__).parent/'model_lock.json').read_text())
    verify_files(directory/'model', model_lock)
    return python, directory/'model'
