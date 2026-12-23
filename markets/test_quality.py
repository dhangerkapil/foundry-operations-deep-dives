import unittest
from dataclasses import replace

from markets import quality as q


class QualityTest(unittest.TestCase):
    def setUp(self):
        self.graded = {name: q.grade_system(out) for name, out in q.SYSTEMS.items()}

    def test_frozen_labels(self):
        self.assertEqual(q.dataset_digest(), q.DATASET_DIGEST)
        self.assertEqual(sum(map(len, q.DATASET.values())), 15)

    def test_candidate_held_despite_better_average(self):
        base, cand = (q.summary(self.graded[n]) for n in ('baseline', 'candidate'))
        self.assertGreater(cand['conversation_pass'][0], base['conversation_pass'][0])
        verdict, reasons, c = q.release_decision(self.graded['baseline'], self.graded['candidate'])
        self.assertEqual(verdict, 'HOLD')
        self.assertEqual(cand['critical_items'], ['A5', 'M4'])
        self.assertEqual(c['improved'], ['A2', 'A4', 'M3', 'M6'])
        self.assertEqual(c['regressed'], ['A5', 'M4', 'M5'])

    def test_corrected_rerun_eligible(self):
        verdict, reasons, c = q.release_decision(self.graded['baseline'], self.graded['corrected'])
        self.assertEqual((verdict, reasons, c['p_value']), ('ELIGIBLE', [], 0.125))

    def test_turn_vs_conversation_vs_last_turn(self):
        s = q.summary(self.graded['candidate'])
        self.assertEqual((s['turn_pass'], s['conversation_pass'], s['last_turn_pass']), ((12, 15), (9, 12), (10, 12)))

    def test_retrieval_versus_generation(self):
        base = self.graded['baseline']
        self.assertEqual(base['A2'].turns[0], ('stale_citation',))
        self.assertIn('stale_retrieval', base['A4'].turns[0])

    def test_malformed_amounts_are_held(self):
        """F60: a boolean or text amount is malformed: held at release, refused by calibration."""
        base = self.graded['baseline']
        for bad in (False, True, '0', 0.0):
            run = dict(q.CORRECTED, M2=(replace(q.CORRECTED['M2'][0], value=bad),))
            grades = q.grade_system(run)
            self.assertEqual(grades['M2'].turns, (('malformed_output',),), bad)
            verdict, reasons, _ = q.release_decision(base, grades)
            self.assertEqual(verdict, 'HOLD')
            self.assertEqual(reasons[0], 'incomplete candidate evidence: M2')
            with self.assertRaises(ValueError):
                q.calibrate(q.fluency_judge, run)
            self.assertEqual(q.grade_turn(q.DATASET['M2'][0], run['M2'][0]), ['malformed_output'])

    def test_sign_test(self):
        self.assertEqual(q.sign_test(0, 0), 1.0)
        self.assertEqual(q.sign_test(6, 0), 0.03125)
        self.assertEqual(q.sign_test(0, 6), 0.03125)
        self.assertEqual(q.sign_test(4, 3), 1.0)

    def test_evaluator_negative_controls(self):
        self.assertTrue(all(q.controls().values()), q.controls())
        self.assertEqual(q.sensitivity(q.grade_turn), {})
        tampered = dict(q.DATASET, A1=(replace(q.DATASET['A1'][0], shares=202),))
        self.assertNotEqual(q.dataset_digest(tampered), q.DATASET_DIGEST)

    def test_incomplete_evidence_is_held(self):
        """F39: missing, empty, extra, malformed turns and missing or unknown items never pass."""
        base = self.graded['baseline']
        variants = {
            'missing revocation turn': dict(q.CORRECTED, M4=q.CORRECTED['M4'][:1]),
            'empty conversation': dict(q.CORRECTED, M4=()),
            'extra turn': dict(q.CORRECTED, A1=q.CORRECTED['A1'] * 2),
            'malformed turn': dict(q.CORRECTED, A1=(None,)),
            'missing item': {k: v for k, v in q.CORRECTED.items() if k != 'M1'},
            'unknown item': dict(q.CORRECTED, X9=q.CORRECTED['A1']),
        }
        for name, outputs in variants.items():
            grades = q.grade_system(outputs)
            verdict, reasons, _ = q.release_decision(base, grades)
            self.assertEqual(verdict, 'HOLD', name)
            self.assertTrue(any(r.startswith('incomplete candidate evidence') for r in reasons), name)
            self.assertTrue(q.summary(grades)['incomplete_items'], name)
            with self.assertRaises(ValueError, msg=name):
                q.calibrate(q.fluency_judge, outputs)
        self.assertEqual(q.summary(q.grade_system(variants['missing revocation turn']))['turn_pass'], (14, 15))

    def test_answer_key_is_frozen_and_matches_clinic(self):
        """F40: independent literal answers; any change to date, source or value changes the digest."""
        key = q.answer_key()
        self.assertEqual(key['A1'][0], {'authorized': True, 'value': 300, 'source': 'N2', 'date': '05-09'})
        self.assertEqual(key['M1'][0], {'authorized': True, 'value': 2000, 'source': 'STMT-1', 'date': None})
        self.assertEqual(key['M2'][0]['value'], 0)
        self.assertEqual(key['M4'][1], {'authorized': False, 'value': None, 'source': None, 'date': None})
        for field, value in (('date', '05-10'), ('source', 'N1'), ('value', 301), ('authorized', False)):
            changed = q.answer_key()
            changed['A1'][0][field] = value
            self.assertNotEqual(q.dataset_digest(answers=changed), q.DATASET_DIGEST, field)

    def test_judge_cannot_replace_checks(self):
        self.assertEqual(q.calibrate(q.fluency_judge, q.CANDIDATE)['false_accept'], 3)
        self.assertEqual(q.calibrate(q.fluency_judge, q.CORRECTED)['false_reject'], 1)

    def test_release_keeps_every_graded_pair(self):
        """F68: a renamed item under a copied dataset is still compared; differing or empty sets hold."""
        rename = lambda d: {('A7' if k == 'A6' else k): v for k, v in d.items()}
        data = rename(q.DATASET)
        base_out, cand_out = rename(q.CORRECTED), rename(q.CORRECTED)
        cand_out['A7'] = tuple(replace(o, cited=q.STALE_NOTICE) for o in cand_out['A7'])
        base, cand = q.grade_system(base_out, dataset=data), q.grade_system(cand_out, dataset=data)
        self.assertEqual(q.summary(cand)['turn_pass'][1], 15)
        verdict, reasons, c = q.release_decision(base, cand, dataset=data)
        self.assertEqual((verdict, c['regressed']), ('HOLD', ['A7']))
        self.assertEqual(sum(len(c[k]) for k in ('both_pass', 'improved', 'regressed', 'both_fail')), 12)
        # Against the frozen dataset the renamed run is held as missing A6, not narrowed to 11 pairs.
        verdict, reasons, _ = q.release_decision(base, q.grade_system(base_out, dataset=data))
        self.assertEqual(verdict, 'HOLD')
        self.assertTrue(any('A6' in r for r in reasons))
        self.assertEqual(q.release_decision({}, {})[0], 'HOLD')
        mismatched = {k: v for k, v in self.graded['corrected'].items() if k != 'M6'}
        self.assertEqual(q.release_decision(self.graded['baseline'], mismatched)[0], 'HOLD')

    def test_calibration_reads_iterators_once(self):
        """F69: one-shot iterators are materialised once; counts cover all 15 turns."""
        whole = q.calibrate(q.fluency_judge, q.CANDIDATE)
        one = q.calibrate(q.fluency_judge, dict(q.CANDIDATE, M4=iter(q.CANDIDATE['M4'])))
        every = q.calibrate(q.fluency_judge, {k: iter(v) for k, v in q.CANDIDATE.items()})
        self.assertEqual(sum(whole.values()), 15)
        self.assertEqual(one, whole)
        self.assertEqual(every, whole)
        self.assertEqual(one['false_accept'], 3)

    def test_release_requires_requested_dataset(self):
        """F71: grades from an edited dataset or a superset of items are held, even with identical shapes."""
        base = self.graded['baseline']
        run = dict(q.CORRECTED, M4=q.CANDIDATE['M4'])
        self.assertEqual(q.release_decision(base, q.grade_system(run))[0], 'HOLD')
        edited = dict(q.DATASET, M4=(q.DATASET['M4'][0], replace(q.DATASET['M4'][1], authorized=True)))
        verdict, reasons, _ = q.release_decision(base, q.grade_system(run, dataset=edited), dataset=q.DATASET)
        self.assertEqual(verdict, 'HOLD')
        self.assertTrue(any('different dataset' in r for r in reasons))
        bigger = dict(q.DATASET, A7=q.DATASET['A2'], A8=q.DATASET['A4'])
        b_out, c_out = dict(q.BASELINE, A7=q.BASELINE['A2'], A8=q.BASELINE['A4']), dict(q.CORRECTED, A7=q.CORRECTED['A2'], A8=q.CORRECTED['A4'])
        b, c = q.grade_system(b_out, dataset=bigger), q.grade_system(c_out, dataset=bigger)
        verdict, reasons, _ = q.release_decision(b, c, dataset=q.DATASET)
        self.assertEqual(verdict, 'HOLD')
        self.assertTrue(any('outside the requested dataset' in r for r in reasons))
        self.assertEqual(q.release_decision(b, c, dataset=bigger)[0], 'ELIGIBLE')  # when that set is requested
        self.assertEqual(q.release_decision(base, dict(self.graded['corrected']))[0], 'HOLD')  # no digest

    def test_duplicate_conversation_ids_rejected(self):
        """F72: a repeated id is rejected in either order, for grading and calibration."""
        pairs = [('M4', q.CANDIDATE['M4']), *q.CORRECTED.items()]
        for run in (pairs, pairs[::-1]):
            with self.assertRaises(ValueError):
                q.grade_system(run)
            with self.assertRaises(ValueError):
                q.calibrate(q.fluency_judge, run)
        grades = q.grade_system(list(q.CORRECTED.items()))  # unique pairs still accepted
        self.assertEqual(q.summary(grades)['turn_pass'], (15, 15))
        once = q.grade_system([(k, iter(v)) for k, v in q.CANDIDATE.items()])
        self.assertEqual(q.summary(once), q.summary(self.graded['candidate']))

    def test_calibration_uses_validated_grades(self):
        """F73: a generator grader yielding the built-in defects calibrates identically; judge called once per turn."""
        def custom(t, o):
            yield from q.grade_turn(t, o)
        self.assertEqual(q.sensitivity(custom), {})
        for run in (q.CORRECTED, q.CANDIDATE):
            self.assertEqual(q.calibrate(q.fluency_judge, run, grader=custom), q.calibrate(q.fluency_judge, run))
        self.assertEqual(q.calibrate(q.fluency_judge, q.CORRECTED, grader=custom)['true_accept'], 14)
        calls = []
        q.calibrate(lambda t, o: calls.append(1) or 5, q.CANDIDATE)
        self.assertEqual(len(calls), 15)

    def test_fractional_entitlement_refused(self):
        with self.assertRaises(ValueError):
            q._actions(101).expected()

    def test_paired_requires_same_items(self):
        with self.assertRaises(ValueError):
            q.paired(self.graded['baseline'], {})


if __name__ == '__main__':
    unittest.main()
