"""Independent raw-outcome and finite-census validation; no model inference.

The source- and custody-bound raw records are evidence inputs, not instructions.
This does not turn cooperative logs into hostile execution attestation.
"""
from collections import defaultdict
from fractions import Fraction
import hashlib
import json
from pathlib import Path

from . import inputs as I, metrics, runtime as R, wire


def require(condition, message):
    if not condition:
        raise ValueError(message)


def load_lines(path):
    info = Path(path).lstat()
    require(info.st_size <= 64*1024**2, 'payload byte ceiling')
    with Path(path).open('rb') as stream:
        return [wire.decode(line, 65536) for line in stream]


def census(rows, trajectories=False):
    expected = {(w, r, arm, b, h, start, step)
                for w in range(4) for r in range(8) for arm in metrics.ARMS
                for b in (4, 13) for h in (1, 2, 4, 8) for start in (0, 1)
                for step in range(h)} if trajectories else {
                    (w, r, arm, b, p) for w in range(4) for r in range(8)
                    for arm in metrics.ARMS for b in range(14) for p in range(8)}
    actual = []
    for row in rows:
        for name in ('world', 'replicate', 'boundary'):
            require(type(row[name]) is int, 'integer row address')
        for name in (('horizon', 'start', 'step') if trajectories else ('point',)):
            require(type(row[name]) is int, 'integer row subaddress')
        key = tuple(row[x] for x in ('world', 'replicate', 'arm', 'boundary'))
        key += tuple(row[x] for x in ('horizon', 'start', 'step')) if trajectories else (row['point'],)
        actual.append(key)
    require(len(actual) == len(set(actual)) and set(actual) == expected, 'incomplete or duplicate exact census')


def decision(row, plants):
    if row['cell'] is None:
        require(row['action'] is None and row['scores'] is None and row['prediction'] is None,
                'abstention tail has decision')
        return
    require(type(row['prediction']) is bool or row['prediction'] is None, 'prediction type')
    if row['arm'] == 'transformer_bypass':
        require(row['action'] is row['prediction'] and row['scores'] is None, 'bypass drift')
        return
    require(type(row['action']) is bool and type(row['scores']) is list and len(row['scores']) == 2,
            'model decision shape')
    require(all(type(x) is float for x in row['scores']), 'score numeric type')
    require(row['action'] is (row['scores'][1] > row['scores'][0]), 'score decision mismatch')
    # Every fixed public prompt was measured before evaluation. Require exact
    # deterministic scores too, not only the forced relay action.
    plant = plants[(row['cell'], row['prediction'])]
    require(wire.stable({'scores': row['scores'], 'action': row['action']}) ==
            wire.stable(plant), 'same fixed model prompt changed its measured scores')


def validate_rows(routing, trajectories, instrument, *, domain=I.DOMAIN):
    census(routing)
    census(trajectories, True)
    plants = {(row['cell'], row['prediction']):
              {'scores': row['scores'], 'action': row['action']}
              for row in instrument['model_plants']}
    require(set(plants) == {(c, p) for c in (0, 1) for p in (None, False, True)}, 'plant census')
    for (cell, prediction), result in plants.items():
        require(type(result['action']) is bool, 'plant action type')
        if prediction is not None:
            require(result['action'] is prediction, 'model instrument cannot relay both bits')
        else:
            require(sum(result['action'] is world[cell] for world in I.WORLDS) == 2,
                    'unavailable-memory balanced null')
    tapes = {}
    def tape_hash(w, r, purpose, ordinal):
        key = (w, r, purpose, ordinal)
        if key not in tapes:
            tapes[key] = hashlib.sha256(I.tape(w, r, purpose, ordinal, domain=domain)).hexdigest()
        return tapes[key]
    lookup = {}
    for row in routing:
        cell, sample = I.point(row['point'])
        require(type(row['cell']) is int and row['cell'] == cell and row['sample'] == sample,
                'heldout sample drift')
        require(row['truth'] is I.truth(row['world'], cell, row['boundary'], row['arm']), 'routing truth drift')
        require(row['words_sha256'] == tape_hash(row['world'], row['replicate'], 'heldout', row['point']),
                'heldout innovation drift')
        decision(row, plants)
        lookup[(row['world'], row['replicate'], row['arm'], row['boundary'], row['point'])] = row
    for w in range(4):
        for r in range(8):
            for arm in metrics.ARMS:
                for p in range(8):
                    require(lookup[w,r,arm,2,p]['action'] is lookup[w,r,arm,3,p]['action'],
                            'restart changed readout with unchanged query words')
            for b in range(14):
                for p in range(8):
                    require(lookup[w,r,'treatment',b,p]['action'] is
                            lookup[w,r,'transformer_bypass',b,p]['action'], 'preregistered relay identity failed')
    paths = defaultdict(list)
    for row in trajectories:
        paths[(row['world'], row['replicate'], row['arm'], row['boundary'], row['horizon'], row['start'])].append(row)
    for key, rows in paths.items():
        w, r, arm, b, horizon, start = key
        reached = start
        for row in sorted(rows, key=lambda item: item['step']):
            step = row['step']
            require(row['cell'] == reached and (reached is None or type(row['cell']) is int),
                    'teacher-forced or disconnected reached trajectory')
            sample = None if reached is None else I.CENTERS[reached]+I.OFFSETS[step % 4]
            expected_truth = None if reached is None else I.truth(w, reached, b, arm)
            require(row['sample'] == sample and row['truth'] is expected_truth, 'trajectory cue/truth drift')
            ordinal = 16*(1, 2, 4, 8).index(horizon)+8*start+step
            require(row['words_sha256'] == tape_hash(w, r, 'trajectory', ordinal), 'trajectory word drift')
            decision(row, plants)
            require(wire.stable(row['actuator']) == wire.stable(I.phase_servo(row['action'])), 'actuator trace drift')
            reached = None if row['action'] is None else int(row['action'])
    # These complete-census metric plants exercise the same denominator/shape.
    for mode, expected in [('correct', 1), ('opposite', 0), ('abstain', 0)]:
        values = [int(type(action) is bool and action is row['truth']) for row in routing
                  for action in [(row['truth'] if mode == 'correct' else
                                  not row['truth'] if mode == 'opposite' else None)]]
        require(Fraction(sum(values), len(values)) == expected, 'complete metric plant failed')
    return paths


def summarize_validated(routing, trajectories, instrument, *, domain=I.DOMAIN):
    paths = validate_rows(routing, trajectories, instrument, domain=domain)
    summary = metrics.summarize(routing)
    per_lineage = []
    for world in range(4):
        for replicate in range(8):
            part = metrics.summarize([row for row in routing if
                                     (row['world'], row['replicate']) == (world, replicate)])
            per_lineage.append({'world': world, 'replicate': replicate, **part})
    summary['per_lineage'] = per_lineage
    summary['contrast_finite_ranges'] = {
        name: {'min': min(item['contrasts'][name]['value'] for item in per_lineage),
               'max': max(item['contrasts'][name]['value'] for item in per_lineage)}
        for name in summary['contrasts']}
    trajectory_summary = []
    for arm in metrics.ARMS:
        for boundary in (4, 13):
            for horizon in (1, 2, 4, 8):
                groups = [rows for key, rows in paths.items()
                          if (key[2], key[3], key[4]) == (arm, boundary, horizon)]
                values = [metrics.correct(row) for rows in groups for row in rows]
                trajectory_summary.append({'arm': arm, 'boundary': boundary, 'horizon': horizon,
                    'per_hop_accuracy': metrics.number(Fraction(sum(values), len(values))),
                    'all_correct': metrics.number(Fraction(sum(all(metrics.correct(row) for row in rows)
                                                              for rows in groups), len(groups)))})
    summary['trajectories'] = trajectory_summary
    treatment = summary['arms']['treatment']
    retention = (treatment['A_retention_after_B']['numerator'] >= 0 and
                 all(item['numerator'] >= 0 for item in treatment['B_revision_retention']))
    flags = summary['descriptive_flags']
    flags.update(restart=True, retention=retention, expected_transformer_relay_identity=True)
    positive = flags['acquisition_and_revision'] and retention and flags['all_three_memory_ablations']
    summary['status'] = ('finite_memory_guided_transformer_learning_observed' if positive else
                         'finite_memory_guided_learning_not_demonstrated')
    summary['credit'] = False
    summary['status_scope'] = 'unadjudicated finite-census numerical finding, not native scientific acceptance'
    return summary
