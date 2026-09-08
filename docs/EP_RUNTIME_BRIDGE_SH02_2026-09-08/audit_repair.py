"""One additive audit correction, charged to the original unchanged attempt budget."""
import fcntl
import json
import os
from pathlib import Path
import shutil
import signal
import subprocess
import time

import check as original


def main():
    with (original.BASE / '.check.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        seal = original.ATTEMPT / 'audit-repair.json'
        if seal.exists():
            raise SystemExit('The one additive correction was already invoked; no retry.')
        start = json.loads((original.ATTEMPT / 'begin.json').read_text())
        for key, path in original.frozen_inputs():
            if start[key] != original.digest(path):
                raise SystemExit('Original frozen input changed: ' + str(path))
        original.gate()
        remaining = original.MAX_SECONDS - (time.time() - start['started_unix'])
        slots = list(original.ATTEMPT.glob('call-*'))
        if remaining <= 0 or len(slots) >= original.MAX_CALLS:
            raise SystemExit('Original shared attempt budget exhausted.')
        built = json.loads((original.ATTEMPT / 'latest-build.json').read_text())
        source = original.ROOT / original.OWNER
        output = original.BUILD / original.OWNER.with_suffix('.olean')
        if (built['source_sha256'] != original.digest(source) or
                built['olean_sha256'] != original.digest(output)):
            raise SystemExit('Refusing a stale or changed source/build pair.')
        frozen = {
            'repair_driver_sha256': original.digest(Path(__file__)),
            'repair_audit_sha256': original.digest(original.BASE / 'axiom_audit_single_pass.lean'),
            'repair_scope_sha256': original.digest(original.BASE / 'AUDIT_REPAIR.md'),
            'source_sha256': original.digest(source),
            'olean_sha256': original.digest(output),
            'original_begin_unix': start['started_unix'],
            'original_budget_seconds': original.MAX_SECONDS,
            'original_max_calls': original.MAX_CALLS,
            'commit': subprocess.check_output(
                ['git', 'rev-parse', 'HEAD'], cwd=original.ROOT, text=True).strip(),
            'new_attempt': False,
            'original_timeout_preserved': 'call-004',
        }
        original.put(seal, frozen)
        slot = original.ATTEMPT / f'call-{len(slots)+1:03d}'
        slot.mkdir()
        shutil.copyfile(source, slot / 'owner.lean')
        argv = ['/Users/parzival/.elan/bin/lean', '--run',
                str(original.BASE / 'axiom_audit_single_pass.lean')]
        paths = [original.BUILD, original.PREVIOUS_LIB, original.CACHE / '.lake/build/lib/lean']
        paths += sorted((original.CACHE / '.lake/packages').glob('*/.lake/build/lib/lean'))
        env = os.environ.copy()
        env['LEAN_PATH'] = os.pathsep.join(map(str, paths))
        record = {'mode': 'audit-instrument-correction', 'argv': argv,
                  'started_unix': time.time(), 'slot': len(slots)+1, **frozen}
        original.put(slot / 'start.json', record)
        with (slot / 'raw.log').open('xb') as log:
            proc = subprocess.Popen(argv, cwd=original.ROOT, env=env, stdout=log,
                                    stderr=subprocess.STDOUT, start_new_session=True)
            try:
                code = proc.wait(timeout=min(300, max(1, int(remaining))))
            except subprocess.TimeoutExpired:
                os.killpg(proc.pid, signal.SIGTERM)
                try:
                    proc.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    os.killpg(proc.pid, signal.SIGKILL)
                    proc.wait()
                code = 124
        record.update(exit_code=code, ended_unix=time.time(), log_sha256=original.digest(slot / 'raw.log'))
        original.put(slot / 'result.json', record)
        print((slot / 'raw.log').read_text()[-24000:])
        print(f'SH02_CORRECTIVE_AUDIT_CALL {len(slots)+1}/{original.MAX_CALLS} exit={code} '
              f'elapsed={time.time()-start["started_unix"]:.1f}s; no budget reset')
        raise SystemExit(code)


if __name__ == '__main__':
    main()
