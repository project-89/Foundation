"""Extract CB-003B profiles from the pinned, clean Foundation tree."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

PIN = '76e72d8a6d0d240e688a1642cf198a71c2f2f4cf'
FIELDS = ('N5', 'xi_geom', 'init_mode', 'n_alive_final', 'Kh_final_by_s', 'Kv_final_by_s',
          'P4D_by_s_final', 'P5D_by_s_final', 'ka5_warp', 'alignment_mode', 'channel_mode',
          'group', 'n_iters_run', 'trajectory_summary')


def capture(root):
    def git(*args):
        return subprocess.check_output(['git', '-C', root, *args], text=True).strip()
    if git('rev-parse', 'HEAD') != PIN or git('status', '--porcelain'):
        raise RuntimeError('Need clean Foundation at ' + PIN)
    folder = root / 'experiments/lattice_physics'
    archive = folder / 'results/exp_lp073b_results.json'
    sources = [archive]
    for code in ('041', '042', '073b', '090'):
        source, = folder.glob('exp_lp' + code + '_*.py')
        sources.append(source)
    hashes = {}
    for file in sources:
        name = str(file.relative_to(root))
        git('ls-files', '--error-unmatch', name)
        hashes[name] = sha256(file.read_bytes()).hexdigest()
    section = 'part3_living_anisotropy_bootstrap_and_hysteresis'
    data = json.loads(archive.read_text())[section]
    rows = []
    for group in ('SU5_N8_full5D', 'SU5_N9', 'SU5_N10', 'SU5_N12'):
        for x in ('xi_10.0000', 'xi_15.0000'):
            for start in ('cold', 'hot'):
                entry = data[group]['living_2ch_L2_full5D'][x][start]
                row = {k: entry[k] for k in FIELDS}
                row['source'] = '/'.join((section, group, 'living_2ch_L2_full5D', x, start))
                rows.append(row)
    return dict(foundation=PIN, sha256=hashes, profiles=rows)


if __name__ == '__main__':
    print(json.dumps(capture(Path(sys.argv[1])), sort_keys=True, indent=2, allow_nan=False))
