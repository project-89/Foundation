"""Bounded source diagnostics only; never a scientific experiment or release."""
import fcntl
import hashlib
import json
import os
from pathlib import Path
import resource
import shutil
import signal
import subprocess
import sys
import time

BASE = Path(__file__).resolve().parent
ROOT = BASE.parents[1]
ATTEMPT = BASE / 'attempt'
CACHE = ROOT / '.lake/build/lib/lean'
BUILD = ATTEMPT / 'lib'
OWNER = Path('Foundation/Rung0_Substrate/ExecutableAssociationKernel.lean')
FROZEN = ['CONTRACT.md', 'CONTRACT_ADDENDUM.md', 'check.py', 'axiom_audit.lean',
          'diagnostics.lean', '.gitignore', 'CONTRACT_REVIEW.md', 'CONTRACT_RECHECK.md']


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def put(p, obj):
    with p.open('x') as f:
        json.dump(obj, f, indent=2, sort_keys=True)
        f.write('\n')


def resources():
    return {'free_bytes': shutil.disk_usage(ROOT).free,
            'artifact_bytes': sum(p.stat().st_size for p in ATTEMPT.rglob('*')
                                  if p.is_file() and not p.is_symlink())}


def limits():
    r = resources()
    if r['free_bytes'] < 20 * 1024**3 + 16 * 1024**2:
        raise RuntimeError('20 GiB reserve/headroom')
    if r['artifact_bytes'] > 84 * 1024**2:
        raise RuntimeError('100 MiB diagnostic budget/headroom')
    return r


def overlay(source, target, relative=Path()):
    target.mkdir(parents=True, exist_ok=True)
    for p in source.iterdir():
        r = relative / p.name
        if r == OWNER.with_suffix('.olean') or r.name.startswith('ExecutableAssociationKernel.'):
            continue
        if r in OWNER.parents:
            overlay(p, target / p.name, r)
        elif not (target / p.name).exists() and not (target / p.name).is_symlink():
            (target / p.name).symlink_to(p, target_is_directory=p.is_dir())


def child_limits():
    resource.setrlimit(resource.RLIMIT_FSIZE, (8 * 1024**2, 8 * 1024**2))


def stop(proc):
    if proc.poll() is not None:
        return
    os.killpg(proc.pid, signal.SIGTERM)
    try:
        proc.wait(timeout=3)
    except subprocess.TimeoutExpired:
        os.killpg(proc.pid, signal.SIGKILL)
        proc.wait()


def main():
    if sys.argv[1:] not in [['begin'], ['build'], ['audit'], ['diagnostics']]:
        raise SystemExit('Usage: check.py begin|build|audit|diagnostics')
    mode = sys.argv[1]
    common = Path(subprocess.check_output(
        ['git', 'rev-parse', '--path-format=absolute', '--git-common-dir'], cwd=ROOT, text=True).strip())
    with (common / 'foundation-coordination-v1/sh06-executable.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        limits()
        frozen = {n: sha(BASE / n) for n in FROZEN}
        frozen.update({n: sha(ROOT / n) for n in ['lean-toolchain', 'lake-manifest.json']})
        inherited = {str(p.relative_to(ROOT)): sha(p) for p in (ROOT / 'Foundation').rglob('*.lean')
                     if p.relative_to(ROOT) != OWNER}
        if mode == 'begin':
            if ATTEMPT.exists() or (ROOT / OWNER).exists():
                raise RuntimeError('Existing attempt/source: no restart')
            if subprocess.check_output(['git', 'status', '--porcelain'], cwd=ROOT).strip():
                raise RuntimeError('Commit preparation in clean worktree first')
            ATTEMPT.mkdir()
            put(ATTEMPT / 'begin.json', {'started_unix': time.time(), 'frozen': frozen,
                'inherited': inherited, 'head': subprocess.check_output(
                    ['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip(),
                'max_seconds': 3600, 'max_calls': 16, 'scientific_credit': False})
            print('SH06 source-authoring attempt begun; 3600 seconds, 16 calls.')
            return
        begin = json.loads((ATTEMPT / 'begin.json').read_text())
        if frozen != begin['frozen'] or inherited != begin['inherited']:
            raise RuntimeError('Frozen preparation or inherited source changed')
        slots = sorted(ATTEMPT.glob('call-*'))
        remaining = 3600 - (time.time() - begin['started_unix'])
        if remaining <= 0 or len(slots) >= 16:
            raise RuntimeError('Shared authoring budget exhausted')
        overlay(CACHE, BUILD)
        output = BUILD / OWNER.with_suffix('.olean')
        if mode != 'build':
            prior = [json.loads((s / 'result.json').read_text()) for s in slots
                     if (s / 'result.json').exists()]
            good = [r for r in prior if r['mode'] == 'build' and r['exit'] == 0]
            if not good or good[-1]['source_sha256'] != sha(ROOT / OWNER) or \
                    good[-1]['olean_sha256'] != sha(output):
                raise RuntimeError('Missing exact successful source build')
        slot = ATTEMPT / f'call-{len(slots)+1:03}'
        slot.mkdir()
        shutil.copyfile(ROOT / OWNER, slot / OWNER.name)
        argv = ['/Users/parzival/.elan/bin/lean']
        argv += ['-o', str(output), str(OWNER)] if mode == 'build' else \
                ['--run', str(BASE / ('axiom_audit.lean' if mode == 'audit' else 'diagnostics.lean'))]
        env = os.environ.copy()
        env['LEAN_PATH'] = os.pathsep.join(map(str, [BUILD, CACHE] + sorted(
            (ROOT / '.lake/packages').glob('*/.lake/build/lib/lean'))))
        rec = {'mode': mode, 'source_sha256': sha(ROOT / OWNER), 'argv': argv,
               'started_unix': time.time(), 'before': limits()}
        put(slot / 'start.json', rec)
        reason = None
        with (slot / 'raw.log').open('xb') as log:
            proc = subprocess.Popen(argv, cwd=ROOT, env=env, stdout=log,
                stderr=subprocess.STDOUT, start_new_session=True, preexec_fn=child_limits)
            try:
                deadline = time.monotonic() + min(300, remaining)
                while proc.poll() is None:
                    limits()
                    if time.monotonic() >= deadline:
                        raise RuntimeError('Per-call/shared time limit')
                    time.sleep(0.25)
            except BaseException as exc:
                reason = str(exc)
                stop(proc)
        rec.update(exit=proc.returncode, finished_unix=time.time(), stop_reason=reason,
                   raw_sha256=sha(slot / 'raw.log'), after=resources())
        if mode == 'build' and proc.returncode == 0:
            rec['olean_sha256'] = sha(output)
        put(slot / 'result.json', rec)
        print(json.dumps(rec, sort_keys=True))
        print((slot / 'raw.log').read_text()[-16000:])
        raise SystemExit(proc.returncode or (1 if reason else 0))


if __name__ == '__main__':
    main()
