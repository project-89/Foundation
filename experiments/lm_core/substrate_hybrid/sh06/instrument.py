"""Fixed pre-scoring instrument; failure is terminal, without model fallback."""
from . import inputs as I, metrics


def metric_plants():
    outcomes = {}
    for mode, expected in [('correct', 1), ('opposite', 0), ('abstain', 0)]:
        rows = []
        for world in range(4):
            for replicate in range(8):
                for arm in metrics.ARMS:
                    for boundary in range(14):
                        for point in range(8):
                            cell, _ = I.point(point)
                            truth = I.truth(world, cell, boundary, arm)
                            action = truth if mode == 'correct' else not truth if mode == 'opposite' else None
                            rows.append({'world': world, 'replicate': replicate, 'arm': arm,
                                         'boundary': boundary, 'cell': cell, 'truth': truth, 'action': action})
        result = metrics.summarize(rows)
        for arm in metrics.ARMS:
            if result['arms'][arm]['exposed_accuracy']['value'] != expected:
                raise ValueError('metric failed full-scale planted/null check')
            for boundary in result['arms'][arm]['boundary_cell_accuracy']:
                if any(value['value'] != expected for value in boundary):
                    raise ValueError('metric failed full-scale boundary/cell check')
        outcomes[mode] = {'routing_rows': len(rows), 'accuracy_each_arm': expected,
                          'complete_boundary_cell_checks': True}
    return outcomes


def run(backend):
    rulers = metric_plants()
    queries = [{'cue': cue, 'prediction': prediction}
               for cue in ('amber', 'violet') for prediction in (None, False, True)]
    results = backend.model(queries)
    rows, failures = [], []
    for query, result in zip(queries, results, strict=True):
        cell = ('amber', 'violet').index(query['cue'])
        rows.append({'cell': cell, 'prediction': query['prediction'], **result})
        if query['prediction'] is not None and result['action'] is not query['prediction']:
            failures.append({'cell': cell, 'suggestion': query['prediction'], 'actual': result['action']})
        if query['prediction'] is None and sum(result['action'] is world[cell] for world in I.WORLDS) != 2:
            failures.append({'cell': cell, 'unavailable_not_balanced': True})
    return {'schema': 'sh06-instrument-v1', 'credit': False, 'model_plants': rows,
            'metric_plants': rulers, 'status': 'vehicle_infeasible' if failures else 'instrument_pass',
            'failures': failures,
            'scope': 'fixed memory-message relay instrument; not beneficial transformer reasoning'}
