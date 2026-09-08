"""Single bounded SH-02 authoring attempt; read-only SH-01/cache reuse."""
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
OWNER = Path('Foundation/Rung0_Substrate/ObservedSuccessorAssociationLearning.lean')
PREVIOUS = Path('Foundation/Rung0_Substrate/BoundedLocalAssociationLearning.lean')
PREVIOUS_LIB = ROOT / 'docs/EP_RUNTIME_BRIDGE_SH01_2026-09-08/attempt/lib'
PREVIOUS_SOURCE_HASH = 'a5b4a758e8dad4f36dea338ed910249a9f7e679693784ac87a0f3ee897c4ead1'
PREVIOUS_OLEAN_HASH = '4705653d7073c25ea923970260d16ef3b6138edc241548fdd9ad5567ab6a01c8'
ATTEMPT = BASE / 'attempt'
BUILD = ATTEMPT / 'lib'
MAX_SECONDS = 5400
MAX_CALLS = 48
MAX_BYTES = 2 * 1024**3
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
    size = sum(p.stat().st_size for p in ATTEMPT.rglob('*')
               if p.is_file() and not p.is_symlink())
    if size >= MAX_BYTES:
        raise SystemExit('Artifact budget reached; no compiler invocation.')
    if (ROOT / 'lean-toolchain').read_bytes() != (CACHE / 'lean-toolchain').read_bytes():
        raise SystemExit('Toolchain mismatch.')
    if digest(ROOT / PREVIOUS) != PREVIOUS_SOURCE_HASH:
        raise SystemExit('Frozen SH-01 source changed.')
    if digest(PREVIOUS_LIB / PREVIOUS.with_suffix('.olean')) != PREVIOUS_OLEAN_HASH:
        raise SystemExit('Frozen SH-01 build changed.')


def frozen_inputs():
    return [('driver_sha256', Path(__file__)),
            ('contract_sha256', BASE / 'ATTEMPT.md'),
            ('audit_sha256', BASE / 'axiom_audit.lean')]


def inherit_cache(source, destination, owned_parts):
    """Overlay only the owned path; all inherited bytes remain read-only links."""
    destination.mkdir(parents=True, exist_ok=True)
    for inherited in source.iterdir():
        target = destination / inherited.name
        if inherited.name == owned_parts[0]:
            if len(owned_parts) > 1:
                inherit_cache(inherited, target, owned_parts[1:])
        elif not target.exists() and not target.is_symlink():
            target.symlink_to(inherited, target_is_directory=inherited.is_dir())


def main():
    mode = sys.argv[1] if len(sys.argv) == 2 else ''
    if mode not in ('begin', 'build', 'audit'):
        raise SystemExit('Usage: check.py begin|build|audit')
    with (BASE / '.check.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if mode == 'begin':
            if (ROOT / OWNER).exists() or ATTEMPT.exists():
                raise SystemExit('Owner/attempt already exists; refusing a new start.')
            gate()
            ATTEMPT.mkdir()
            put(ATTEMPT / 'begin.json', {
                'started_unix': time.time(), 'budget_seconds': MAX_SECONDS,
                'max_calls': MAX_CALLS, 'max_bytes': MAX_BYTES, 'owner': str(OWNER),
                'base_commit': subprocess.check_output(
                    ['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip(),
                **{key: digest(path) for key, path in frozen_inputs()},
                'sh01_source_sha256': PREVIOUS_SOURCE_HASH,
                'sh01_olean_sha256': PREVIOUS_OLEAN_HASH,
                'scientific_credit': False,
            })
            print('SH02_BEGIN: one shared 5400-second / 48-call budget')
            return
        start = json.loads((ATTEMPT / 'begin.json').read_text())
        for key, path in frozen_inputs():
            if start[key] != digest(path):
                raise SystemExit('Frozen input changed: ' + str(path))
        gate()
        remaining = MAX_SECONDS - (time.time() - start['started_unix'])
        slots = list(ATTEMPT.glob('call-*'))
        if remaining <= 0 or len(slots) >= MAX_CALLS:
            raise SystemExit('Shared attempt budget exhausted.')
        if mode == 'audit':
            built = json.loads((ATTEMPT / 'latest-build.json').read_text())
            if built['source_sha256'] != digest(ROOT / OWNER):
                raise SystemExit('Audit refuses a stale owner build.')
        inherit_cache(PREVIOUS_LIB, BUILD, OWNER.with_suffix('.olean').parts)
        output = BUILD / OWNER.with_suffix('.olean')
        output.parent.mkdir(parents=True, exist_ok=True)
        if output.is_symlink():
            raise SystemExit('Refusing to write through an output symlink.')
        paths = [BUILD, PREVIOUS_LIB, CACHE / '.lake/build/lib/lean']
        paths += sorted((CACHE / '.lake/packages').glob('*/.lake/build/lib/lean'))
        env = os.environ.copy()
        env['LEAN_PATH'] = os.pathsep.join(map(str, paths))
        lean = str(Path('/Users/parzival/.elan/bin/lean'))
        argv = ([lean, '-o', str(output), str(OWNER)] if mode == 'build'
                else [lean, '--run', str(BASE / 'axiom_audit.lean')])
        slot = ATTEMPT / f'call-{len(slots)+1:03d}'
        slot.mkdir()
        shutil.copyfile(ROOT / OWNER, slot / 'owner.lean')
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
        if code == 0 and mode == 'build':
            record['olean_sha256'] = digest(output)
        put(slot / 'result.json', record)
        if code == 0 and mode == 'build':
            (ATTEMPT / 'latest-build.json').write_text(json.dumps(record, indent=2)+'\n')
        print((slot / 'raw.log').read_text()[-24000:])
        print(f'SH02_CALL {len(slots)+1}/{MAX_CALLS} mode={mode} exit={code} elapsed={time.time()-start["started_unix"]:.1f}s')
        raise SystemExit(code)


if __name__ == '__main__':
    main()
