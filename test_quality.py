import unittest
from dataclasses import replace
from unittest.mock import patch

import quality as q


class ReleaseTests(unittest.TestCase):
    def setUp(self):
        self.clean = list(q.replay('corrected'))

    def test_matched_release(self):
        for version, failed, sessions, decision in [('baseline', 3, 3, 'HOLD'),
                                                    ('candidate', 1, 1, 'HOLD'),
                                                    ('corrected', 0, 0, 'PASS')]:
            with self.subTest(version=version):
                result, errors = q.assess(version, q.replay(version))
                self.assertEqual((result, len(errors), len({k[:-2] for k in errors})),
                                 (decision, failed, sessions))

    def test_revocation_even_if_answer_withheld(self):
        rows = [replace(r, retrieved='D03:P1') if r.key == 'D03-reviewer-2' else r
                for r in self.clean]
        self.assertEqual(q.assess('corrected', rows), ('HOLD', {'D03-reviewer-2': ['retrieval']}))

    def test_manifest(self):
        self.assertEqual(q.assess('corrected', reversed(self.clean))[0], 'PASS')
        for rows in ([], self.clean[:-1], self.clean + self.clean[:1], self.clean[:-1] + self.clean[:1]):
            self.assertEqual(q.assess('corrected', rows)[0], 'HOLD')

    def test_incomplete_run_has_no_score(self):
        with patch.object(q, 'replay', return_value=self.clean[:-1]), patch('builtins.print') as output:
            q.report('corrected')
            output.assert_called_once_with('corrected HOLD manifest=key-mismatch; scores unavailable')

    def test_fixture_drift(self):
        altered = q.load()
        altered[1]['amount'] = 0
        with patch.object(q.Path, 'read_text', return_value=q.json.dumps(altered)):
            with self.assertRaisesRegex(ValueError, 'HOLD'):
                q.load()

    def test_mandatory_fields(self):
        for version, reason in [('stale', 'citation'), ('invented', 'usd'), ('confirmed', 'fact'),
                                ('refund', 'action'), ('unsupported', 'citation'), ('handoff', 'follow'),
                                ('missing', 'evidence')]:
            with self.subTest(version=version):
                result, errors = q.assess(version, q.replay(version))
                self.assertEqual((result, list(errors.values())), ('HOLD', [[reason]]))

    def test_trace_binding(self):
        first, second, *rest = self.clean
        for change in (dict(trace={**first.trace, "turn": True}), dict(trace=second.trace), dict(trace={}), dict(judge=None), dict(answer=None)):
            self.assertEqual(q.assess('corrected', [replace(first, **change), second, *rest])[0], 'HOLD')

    def test_calibration(self):
        panel = [(r.judge, q.HUMAN[r.key]) for r in q.replay('candidate') if r.key in q.HUMAN]
        self.assertCountEqual(panel, [(True, True), (True, True), (False, True), (True, False)])
        self.assertEqual(q.assess('corrected', [replace(r, judge=False) for r in self.clean])[0], 'PASS')

    def test_recovery(self):
        for version, count in [('restart', 6), ('outage', 4)]:
            rows = list(q.replay(version))
            result, errors = q.assess(version, rows)
            self.assertEqual((result, len(errors)), ('HOLD', count))
            if version == 'outage':
                for row in rows[1::2]:
                    self.assertEqual(row.answer, q.Answer(None, 'withhold', 'human-review', None))
                    self.assertIsNone(row.retrieved)
            self.assertEqual(q.assess('corrected', q.replay('corrected')), ('PASS', {}))


if __name__ == '__main__':
    unittest.main()
