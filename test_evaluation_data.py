import json
import unittest
from evaluation_data import records


class ExportTests(unittest.TestCase):
    def test_paired_examples_preserve_critical_disagreement(self):
        candidate = list(records('candidate'))
        fixed = list(records('corrected'))
        self.assertEqual(len(set(r['case_key'] for r in fixed)), 12)
        self.assertEqual([{k:v for k,v in r.items() if k != 'response'} for r in candidate],
                         [{k:v for k,v in r.items() if k != 'response'} for r in fixed])
        self.assertEqual([r['case_key'] for r in candidate if r['response'] != r['ground_truth']],
                         ['D03-reviewer-2'])
        self.assertTrue(all(r['response']==r['ground_truth'] for r in fixed))
        for r in fixed:
            if r['case_key'] in ('D02-agent-2', 'D03-reviewer-2'):
                self.assertEqual(r['context'], 'No authorized source.')
                self.assertIsNone(json.loads(r['ground_truth'])['citation'])
