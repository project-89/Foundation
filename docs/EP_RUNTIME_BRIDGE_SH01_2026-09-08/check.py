"""Bounded, creditless SH-01 Lean authoring; never builds shared dependencies."""
import fcntl
import hashlib
import json
import os
from pathlib import Path
import shutil
import signal
import subprocess
import sys
import time

BASE = Path(__file__).resolve().parent
ROOT = BASE.parents[1]
CACHE = Path('/Users/parzival/workspace/foundation-main')
OWNER = Path('Foundation/Rung0_Substrate/BoundedLocalAssociationLearning.lean')
BUILD = BASE / 'attempt' / 'lib'
ATTEMPT = BASE / 'attempt'
MOD = 'Foundation.Rung0_Substrate.BoundedLocalAssociationLearning'
MAX_SECONDS = 7200
MAX_CALLS = 72
MAX_BYTES = 6 * 1024**3
FREE_BYTES = 20 * 1024**3


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def put(path, value):
    with path.open('x') as stream:
        json.dump(value, stream, indent=2, sort_keys=True)
        stream.write('\n')


def gate():
    if shutil.disk_usage(ROOT).free < FREE_BYTES:
        raise SystemExit('Disk reserve reached; no compiler invocation.')
    size = sum(p.stat().st_size for p in ATTEMPT.rglob('*') if p.is_file())
    if size >= MAX_BYTES:
        raise SystemExit('Artifact budget reached; no compiler invocation.')
    if (ROOT / 'lean-toolchain').read_bytes() != (CACHE / 'lean-toolchain').read_bytes():
        raise SystemExit('Toolchain mismatch.')


def main():
    mode = sys.argv[1] if len(sys.argv) == 2 else ''
    if mode not in ('begin', 'build', 'audit'):
        raise SystemExit('Usage: check.py begin|build|audit')
    BASE.mkdir(exist_ok=True)
    with (BASE / '.check.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if mode == 'begin':
            if (ROOT / OWNER).exists() or ATTEMPT.exists():
                raise SystemExit('Owner/attempt already exists; refusing a new start.')
            ATTEMPT.mkdir()
            gate()
            put(ATTEMPT / 'begin.json', {
                'started_unix': time.time(), 'budget_seconds': MAX_SECONDS,
                'max_calls': MAX_CALLS, 'owner': str(OWNER),
                'base_commit': subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip(),
                'driver_sha256': digest(Path(__file__)),
                'contract_sha256': digest(BASE / 'ATTEMPT.md'),
                'audit_sha256': digest(BASE / 'axiom_audit.lean'),
                'hypothesis_sha256': digest(ROOT / 'experiments/lm_core/hypotheses/LMHYP-0041.json'),
                'scientific_credit': False,
            })
            print('SH01_BEGIN: one shared 7200-second / 72-call budget')
            return
        start = json.loads((ATTEMPT / 'begin.json').read_text())
        for key, path in [('driver_sha256', Path(__file__)),
                          ('contract_sha256', BASE / 'ATTEMPT.md'),
                          ('audit_sha256', BASE / 'axiom_audit.lean'),
                          ('hypothesis_sha256', ROOT / 'experiments/lm_core/hypotheses/LMHYP-0041.json')]:
            if start[key] != digest(path):
                raise SystemExit('Frozen input changed: ' + str(path))
        gate()
        remaining = MAX_SECONDS - (time.time() - start['started_unix'])
        slots = list(ATTEMPT.glob('call-*'))
        if remaining <= 0 or len(slots) >= MAX_CALLS:
            raise SystemExit('Shared attempt budget exhausted.')
        slot = ATTEMPT / f'call-{len(slots)+1:03d}'
        slot.mkdir()
        shutil.copyfile(ROOT / OWNER, slot / 'owner.lean')
        output = BUILD / OWNER.with_suffix('.olean')
        output.parent.mkdir(parents=True, exist_ok=True)
        paths = [BUILD, CACHE / '.lake/build/lib/lean']
        paths += sorted((CACHE / '.lake/packages').glob('*/.lake/build/lib/lean'))
        env = os.environ.copy()
        env['LEAN_PATH'] = os.pathsep.join(map(str, paths))
        if mode == 'build':
            argv = [str(Path('/Users/parzival/.elan/bin/lean')), '-o', str(output), str(OWNER)]
        else:
            built = json.loads((ATTEMPT / 'latest-build.json').read_text())
            if built['source_sha256'] != digest(ROOT / OWNER):
                raise SystemExit('Audit refuses a stale owner build.')
            argv = [str(Path('/Users/parzival/.elan/bin/lean')), '--run', str(BASE / 'axiom_audit.lean')]
        record = {'mode': mode, 'argv': argv, 'source_sha256': digest(ROOT / OWNER),
                  'started_unix': time.time(), 'slot': len(slots)+1}
        put(slot / 'start.json', record)
        timeout = min(300, max(1, int(remaining)))
        with (slot / 'raw.log').open('xb') as log:
            proc = subprocess.Popen(argv, cwd=ROOT, env=env, stdout=log,
                                    stderr=subprocess.STDOUT, start_new_session=True)
            try:
                code = proc.wait(timeout=timeout)
            except subprocess.TimeoutExpired:
                os.killpg(proc.pid, signal.SIGTERM)
                try:
                    proc.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    os.killpg(proc.pid, signal.SIGKILL)
                    proc.wait()
                code = 124
        record.update(exit_code=code, ended_unix=time.time(), log_sha256=digest(slot / 'raw.log'))
        put(slot / 'result.json', record)
        if code == 0 and mode == 'build':
            (ATTEMPT / 'latest-build.json').write_text(json.dumps(record, indent=2)+'\n')
        print((slot / 'raw.log').read_text()[-24000:])
        print(f'SH01_CALL {len(slots)+1}/{MAX_CALLS} mode={mode} exit={code} elapsed={time.time()-start["started_unix"]:.1f}s')
        raise SystemExit(code)


if __name__ == '__main__':
    main()
