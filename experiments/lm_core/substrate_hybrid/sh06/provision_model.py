"""One explicit engineering provisioning command; never invoked by the runner.

Creates an exclusive dedicated environment and exact six-file checkpoint from
the pinned revision. A failed partial destination remains evidence, not a cache
to overwrite/retry. No model import, loading, inference or task seeds occur.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import selectors
import subprocess
import sys
import time
from types import SimpleNamespace
import urllib.request

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from experiments.lm_core.substrate_hybrid.sh06 import wire, model_runtime, process_harness
from experiments.lm_core.substrate_hybrid.sh06.adapter import verify_files


def write_new(path, value):
    raw = wire.stable(value)
    with Path(path).open('xb') as stream:
        stream.write(raw)
        stream.flush()
        os.fsync(stream.fileno())
    return {'sha256': hashlib.sha256(raw).hexdigest(), 'bytes': len(raw)}


def phase(argv, root, environment, budget, seconds, *, capture=False):
    """Bounded provisioning subprocess with sampled disk/RSS and drained pipes."""
    proc = subprocess.Popen(argv, cwd=root, env=environment, stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE, start_new_session=True)
    record = SimpleNamespace(process=proc, closed=False, rss_limit=4*1024**3, peak_observed_rss=0)
    budget.workers.append(record)
    deadline = min(budget.deadline, time.monotonic()+seconds)
    saved = bytearray()
    counts = {'stdout': 0, 'stderr': 0}
    try:
        with selectors.DefaultSelector() as selector:
            selector.register(proc.stdout, selectors.EVENT_READ, 'stdout')
            selector.register(proc.stderr, selectors.EVENT_READ, 'stderr')
            while selector.get_map():
                budget.check()
                if time.monotonic() >= deadline:
                    raise TimeoutError('provisioning subprocess deadline')
                for key, _ in selector.select(0.1):
                    chunk = os.read(key.fileobj.fileno(), 65536)
                    if not chunk:
                        selector.unregister(key.fileobj)
                        continue
                    counts[key.data] += len(chunk)
                    if counts[key.data] > 16*1024**2:
                        raise RuntimeError('provisioning subprocess stream ceiling')
                    if capture and key.data == 'stdout':
                        saved.extend(chunk)
                    else:
                        stream = sys.stdout.buffer if key.data == 'stdout' else sys.stderr.buffer
                        stream.write(chunk)
                        stream.flush()
        code = proc.wait(timeout=max(0.001, deadline-time.monotonic()))
        if code != 0:
            raise RuntimeError('provisioning subprocess failed with exit'+str(code))
        return bytes(saved)
    finally:
        # Reap and establish process-group absence on both success and failure.
        process_harness.stop_group(proc)
        record.closed = True
        proc.stdout.close()
        proc.stderr.close()


def provision(root, output):
    common = Path(subprocess.check_output(['git', 'rev-parse', '--path-format=absolute', '--git-common-dir'],
                                         cwd=root, text=True).strip())
    directory = common/model_runtime.RELATIVE
    if shutil.disk_usage(common).free < 20*1024**3:
        raise ValueError('disk reserve unavailable')
    directory.mkdir(exist_ok=False)
    started = time.monotonic()
    budget = process_harness.Budget(common, seconds=1800)
    environment = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', PYTHONNOUSERSITE='1', PIP_NO_CACHE_DIR='1')
    # This private venv, not the research runtime, receives the pinned model
    # packages. Resolver-selected transitives are recorded/sealed before science.
    phase([sys.executable, '-I', '-B', '-m', 'venv', str(directory/'venv')], root, environment, budget, 120)
    python = directory/'venv/bin/python'
    phase([str(python), '-I', '-B', '-m', 'pip', 'install', '--only-binary=:all:',
                    '--disable-pip-version-check', '--no-cache-dir', '--report', str(directory/'pip-report.json'),
                    'numpy==2.2.6', 'torch==2.9.1', 'transformers==5.5.0', 'safetensors==0.6.2'],
                   root, environment, budget, 1200)
    versions = json.loads(phase([str(python), '-I', '-B', '-c',
        "import importlib.metadata,json;print(json.dumps({n:importlib.metadata.version(n) for n in ['numpy','torch','transformers','safetensors']}))"],
        root, environment, budget, 30, capture=True))
    if versions != {'numpy': '2.2.6', 'torch': '2.9.1', 'transformers': '5.5.0', 'safetensors': '0.6.2'}:
        raise ValueError('package version mismatch')
    lock = json.loads((Path(__file__).parent/'model_lock.json').read_text())
    model = directory/'model'
    model.mkdir()
    download_rows = []
    for name, record in sorted(lock['files'].items()):
        budget.check()
        url = f"https://huggingface.co/{lock['model_id']}/resolve/{lock['revision']}/{name}"
        size = 0
        with urllib.request.urlopen(url, timeout=120) as response, (model/name).open('xb') as stream:
            while True:
                budget.check()
                if time.monotonic()-started > 1800 or shutil.disk_usage(common).free < 20*1024**3:
                    raise RuntimeError('provisioning time/disk bound')
                chunk = response.read(1024*1024)
                if not chunk:
                    break
                size += len(chunk)
                if size > record['size']:
                    raise ValueError('download exceeds pinned size')
                stream.write(chunk)
            stream.flush()
            os.fsync(stream.fileno())
        if size != record['size']:
            raise ValueError('download is incomplete')
        download_rows.append({'name': name, 'bytes': size, 'url': url,
                              'sha256': hashlib.sha256((model/name).read_bytes()).hexdigest()})
    verify_files(model, lock)
    budget.check()
    sealed = {'schema': 'sh06-runtime-inventory-v1', 'venv': model_runtime.inventory(directory/'venv'),
              'model': download_rows, 'packages': versions,
              'pip_report_sha256': hashlib.sha256((directory/'pip-report.json').read_bytes()).hexdigest()}
    inventory_record = write_new(directory/'inventory.json', sealed)
    budget.check()
    result = {'schema': 'sh06-provisioned-runtime-v1', 'credit': False,
              'relative_to_git_common': model_runtime.RELATIVE,
              'inventory_sha256': inventory_record['sha256'], 'inventory_bytes': inventory_record['bytes'],
              'python_sha256': hashlib.sha256(python.read_bytes()).hexdigest(), 'packages': versions,
              'model_lock_sha256': hashlib.sha256((Path(__file__).parent/'model_lock.json').read_bytes()).hexdigest(),
              'model_loaded': False, 'model_inference': False, 'scientific_seeds': False,
              'provisioning_seconds': time.monotonic()-started}
    result['resource_scope'] = 'sampled disk/process-group RSS during subprocesses and between bounded network reads; trusted pinned interpreter/base standard library, not a hermetic OS/runtime certificate'
    Path(output).parent.mkdir(parents=True, exist_ok=True)
    write_new(output, result)
    print(json.dumps(result, sort_keys=True))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    provision(Path('.').resolve(), args.output)
