"""One bounded, non-restarting, four-owner SH05 continual-memory authoring attempt."""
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
CACHE = ROOT / '.lake/build/lib/lean'
ATTEMPT = BASE / 'attempt'
BUILD = ATTEMPT / 'lib'
NAMES = {'admission': 'RepeatedAssociationAdmission', 'cue': 'NoisyOscillatorCueReadout',
         'lineage': 'ContinualAssociationLineage', 'controls': 'ContinualAssociationControls'}
OWNERS = {k: Path('Foundation/Rung0_Substrate') / (v + '.lean') for k, v in NAMES.items()}
FROZEN = {
    'BoundedLocalAssociationLearning': (
        'a5b4a758e8dad4f36dea338ed910249a9f7e679693784ac87a0f3ee897c4ead1',
        '703e6c6936a379ef5210ba1f3ace91a1d238f56eda6cb8c6add99d89b72c604a'),
    'ObservedSuccessorAssociationLearning': (
        '0a2c048c3efac75dc5f796314f8d5fa5c32448afec40b0e4d2b315f36f9ae90b',
        'c04d0f306364ccae0a5d3637cf3e7e033a37ec4604d79c40b0bac45a76351a75'),
    'BoundedSuccessorActuation': (
        'a1d0cce21db76945c895f2d84163d2b4799ea8414d06623e30e9fe5dac77cd91',
        '07dd3c61a6ec19c321df6c30c7482042f58489b31eb7aa2f748c014755051c5c'),
    'FiniteSuccessorTrajectories': (
        '1e9e1111863a795f57eb9b2c4059baab009e5de7cf9f02ed2bffcc5bb37b595f',
        '548c398b5ac0308fdce74a717ae0e8e4e8f62b7b4dad06cdb152d5d4e644bd9f'),
    'DelayedSuccessorEligibility': (
        '8c6598666ab223127139a9f8dfe89c7b3d3ec5380cd3207d5daf7b5252d1ecf8',
        '221fd0cbfe6a2f75a91eb91537d2ed5ec7e092a699f6a96e53e8b4b6ea2e539c')}
FROZEN.update({
  "SuccessorTrajectoryPushforward": [
    "c5c000ff7b3c3d364880d4610c2428d99beea1b45d921793601ef85588dad3d2",
    "2240f5a849f942e4a548852827592da51a95c20ec0f371b7bc4267075ea49a02"
  ],
  "RewardGatedSuccessorCredit": [
    "c97e5db31a89df68f79522b944ca256d8c030fb7463e6d72b4453f7ea69f76c2",
    "98c53b55e18eac88c2bc6ddf128c2c6562c7dc5e7a98c9b52c9aac7afaa2d723"
  ],
  "RewardCreditControls": [
    "3fe533352415d47e04c95e55f40e98c63a4f56a3498c31099808a4bf901dd3d1",
    "7a1c1c4c8df8cd210dde86e352f9a21e97780a8cbae274a8edec7bc06fa76b0e"
  ],
  "RewardCreditAlignment": [
    "a81e4567fdc6fa90675ef2e612897b6af13c189eea15cbbb1be1949f2ff73353",
    "a2b5a872cdc99e99161e27b582fdd03ca6f48d873c1b4c95f1cdf48d2135ff58"
  ]
})
MAX_SECONDS, MAX_CALLS = 14400, 96


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def put(p, value):
    with p.open('x') as f:
        json.dump(value, f, indent=2, sort_keys=True)
        f.write('\n')


def inputs():
    return {n: digest(BASE / n) for n in ('ATTEMPT.md', 'check.py', 'axiom_audit.lean')}


def gate():
    if shutil.disk_usage(ROOT).free < 20 * 1024**3:
        raise SystemExit('Free disk reserve reached.')
    if sum(p.stat().st_size for p in ATTEMPT.rglob('*')
           if p.is_file() and not p.is_symlink()) >= 2 * 1024**3:
        raise SystemExit('New artifact budget reached.')
    for name, (source, olean) in FROZEN.items():
        p = Path('Foundation/Rung0_Substrate') / (name + '.lean')
        if digest(ROOT / p) != source or digest(CACHE / p.with_suffix('.olean')) != olean:
            raise SystemExit('Frozen inherited owner/cache changed: ' + name)


def overlay(source, destination, relative=Path()):
    destination.mkdir(parents=True, exist_ok=True)
    for p in source.iterdir():
        r = relative / p.name
        if r in [v.with_suffix('.olean') for v in OWNERS.values()]:
            continue
        if any(r in v.parents for v in OWNERS.values()):
            overlay(p, destination / p.name, r)
        elif not (destination / p.name).exists() and not (destination / p.name).is_symlink():
            (destination / p.name).symlink_to(p, target_is_directory=p.is_dir())


def main():
    args = sys.argv[1:]
    if args not in [['begin'], ['audit']] + [['build', k] for k in OWNERS]:
        raise SystemExit('Usage: check.py begin | build admission|cue|lineage|controls | audit')
    mode, key = args[0], args[1] if len(args) > 1 else None
    with (BASE / '.check.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        gate()
        if mode == 'begin':
            if ATTEMPT.exists() or any((ROOT / p).exists() for p in OWNERS.values()):
                raise SystemExit('Attempt/owner exists: refusing restart.')
            if subprocess.check_output(['git', 'status', '--porcelain'], cwd=ROOT).strip():
                raise SystemExit('Contract must be committed in a clean worktree before begin.')
            ATTEMPT.mkdir()
            put(ATTEMPT / 'begin.json', {
                'started_unix': time.time(), 'budget_seconds': MAX_SECONDS,
                'max_calls': MAX_CALLS, 'frozen_inputs': inputs(),
                'base_commit': subprocess.check_output(['git', 'rev-parse', 'HEAD'],
                                                       cwd=ROOT, text=True).strip(),
                'inherited': FROZEN, 'owners': {k: str(v) for k, v in OWNERS.items()},
                'scientific_credit': False})
            print('SH05_CONTINUAL_MEMORY_BEGIN: one 14400-second / 96-call attempt')
            return
        start = json.loads((ATTEMPT / 'begin.json').read_text())
        if start['frozen_inputs'] != inputs():
            raise SystemExit('Frozen contract/driver/audit changed.')
        remaining = MAX_SECONDS - (time.time() - start['started_unix'])
        slots = sorted(ATTEMPT.glob('call-*'))
        if remaining <= 0 or len(slots) >= MAX_CALLS:
            raise SystemExit('Shared attempt budget exhausted.')
        required = list(OWNERS) if mode == 'audit' else list(OWNERS)[:list(OWNERS).index(key)]
        for k in required:
            built = json.loads((ATTEMPT / ('latest-' + k + '.json')).read_text())
            if built['sources'][k] != digest(ROOT / OWNERS[k]):
                raise SystemExit('Stale source build: ' + k)
            if built['olean_sha256'] != digest(BUILD / OWNERS[k].with_suffix('.olean')):
                raise SystemExit('Stale olean build: ' + k)
            for dep, sha in built['sources'].items():
                if list(OWNERS).index(dep) < list(OWNERS).index(k) and digest(ROOT / OWNERS[dep]) != sha:
                    raise SystemExit('Stale inherited new-owner build: ' + k)
        overlay(CACHE, BUILD)
        env = os.environ.copy()
        paths = [BUILD, CACHE] + sorted((ROOT / '.lake/packages').glob('*/.lake/build/lib/lean'))
        env['LEAN_PATH'] = os.pathsep.join(map(str, paths))
        output = BUILD / OWNERS[key].with_suffix('.olean') if key else None
        if output and output.is_symlink():
            raise SystemExit('Refusing output symlink.')
        lean = '/Users/parzival/.elan/bin/lean'
        argv = ([lean, '-o', str(output), str(OWNERS[key])] if key
                else [lean, '--run', str(BASE / 'axiom_audit.lean')])
        slot = ATTEMPT / f'call-{len(slots)+1:03d}'
        slot.mkdir()
        sources = {}
        for k, p in OWNERS.items():
            if (ROOT / p).exists():
                shutil.copyfile(ROOT / p, slot / p.name)
                sources[k] = digest(ROOT / p)
        record = {'mode': mode, 'owner': key, 'sources': sources, 'argv': argv,
                  'started_unix': time.time(), 'slot': len(slots)+1}
        put(slot / 'start.json', record)
        with (slot / 'raw.log').open('xb') as log:
            proc = subprocess.Popen(argv, cwd=ROOT, env=env, stdout=log,
                                    stderr=subprocess.STDOUT, start_new_session=True)
            try:
                code = proc.wait(timeout=min(300 if key else 900, max(1, int(remaining))))
            except subprocess.TimeoutExpired:
                os.killpg(proc.pid, signal.SIGTERM)
                try:
                    proc.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    os.killpg(proc.pid, signal.SIGKILL)
                    proc.wait()
                code = 124
        record.update(exit_code=code, ended_unix=time.time(), log_sha256=digest(slot / 'raw.log'))
        if code == 0 and key:
            record['olean_sha256'] = digest(output)
        put(slot / 'result.json', record)
        if code == 0 and key:
            (ATTEMPT / ('latest-' + key + '.json')).write_text(json.dumps(record, indent=2)+'\n')
        print((slot / 'raw.log').read_text()[-20000:])
        print(f'SH05_CONTINUAL_MEMORY_CALL {len(slots)+1}/{MAX_CALLS} {mode} {key} exit={code} elapsed={time.time()-start["started_unix"]:.1f}s')
        raise SystemExit(code)


if __name__ == '__main__':
    main()
