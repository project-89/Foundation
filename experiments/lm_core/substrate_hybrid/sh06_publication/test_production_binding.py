"""Read-only fixed source/dependency binding tests, never model or learner runs."""
import hashlib
import json
from pathlib import Path
import unittest

from experiments.lm_core.command_center import research_hypotheses, work_objects
from experiments.lm_core.substrate_hybrid.sh06_publication import validator as V
from experiments.lm_core.substrate_hybrid.sh06_publication.production_binding import BINDING


class FixedBindingTests(unittest.TestCase):
    def setUp(self):
        self.root = Path(__file__).resolve().parents[4]

    def test_exact_real_source_closure(self):
        BINDING.check()
        paths = {seal.path for seal in BINDING.sources}
        prereg = json.loads((self.root / V.PREREG).read_text())
        self.assertEqual(prereg['protocol_id'], V.PROTOCOL)
        self.assertTrue({V.SOURCE+'/'+name for name in prereg['implementation_files']} <= paths)
        self.assertIn('experiments/lm_core/substrate_hybrid/sh06_translation/process_control.py', paths)
        self.assertIn('experiments/lm_core/run_exact_python.sh', paths)
        for seal in BINDING.sources:
            path = self.root / seal.path
            self.assertFalse(path.is_symlink(), seal.path)
            self.assertEqual(path.stat().st_nlink, 1, seal.path)
            raw = path.read_bytes()
            self.assertEqual((len(raw), hashlib.sha256(raw).hexdigest()),
                             (seal.bytes, seal.sha256), seal.path)

    def test_actual_distinct_complete_dependencies(self):
        self.assertEqual(len({d.work_id for d in BINDING.dependencies}), len(BINDING.dependencies))
        for dep in BINDING.dependencies:
            records = work_objects.load_objects(self.root, work_id=dep.work_id,
                verify_git=False, require_active=False, authority_only=True)
            closure = work_objects.validate_closure(records, dep.work_id)
            self.assertEqual(closure['work_spec']['object_sha256'], dep.work_spec_sha256, dep.stage)
            decisions = [r for r in records if r['object_type']=='decision'
                         and r['object_sha256']==dep.decision_sha256]
            self.assertEqual(len(decisions), 1, dep.stage)
            self.assertEqual(decisions[0]['work_spec_sha256'], dep.work_spec_sha256)
            self.assertEqual(decisions[0]['disposition'], 'complete')

    def test_empirical_question_is_open_and_separate(self):
        record = json.loads((self.root/'experiments/lm_core/hypotheses/LMHYP-0042.json').read_text())
        self.assertEqual(record['definition_sha256'], research_hypotheses.definition_sha256(record))
        self.assertEqual(record['state'], 'open')
        self.assertEqual(record['kind'], 'empirical')
        self.assertEqual(record['claim_ceiling']['max_rung'], 0)
        self.assertEqual(record['links']['evidence'], [])
        self.assertEqual(record['parent_hypothesis_ids'], [])
        self.assertIn('Lookup', record['statement'])

    def test_fixed_no_retry_no_selection_and_payload_contract(self):
        prereg = json.loads((self.root/V.PREREG).read_text())
        self.assertEqual(prereg['model']['selection_budget'], 0)
        self.assertEqual(prereg['model']['online_weight_updates'], 0)
        self.assertEqual(prereg['budgets']['max_attempts'], 1)
        self.assertEqual(prereg['task']['lineages'], 32)
        self.assertEqual(BINDING.payloads, ('accounting.json', 'events.jsonl', 'findings.json',
            'inputs.jsonl', 'instrument.json', 'lineages.jsonl', 'routing.jsonl', 'trajectories.jsonl'))
        self.assertEqual(BINDING.max_file_bytes, 64*1024**2)
        self.assertEqual(BINDING.max_corpus_bytes, 256*1024**2)


if __name__ == '__main__':
    unittest.main(verbosity=2)
