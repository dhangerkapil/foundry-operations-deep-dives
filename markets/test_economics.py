import unittest
from fractions import Fraction

from markets import economics as econ


class EconomicsTest(unittest.TestCase):
    def test_each_case_has_exactly_the_expected_pass(self):
        for case, expected in econ.EXPECTED.items():
            passing = [name for name, r in econ.replay(case) if r.verdict == 'PASS']
            self.assertEqual(passing, [expected], case)

    def test_worked_numbers_match_clinics(self):
        surv = dict(econ.replay('surveillance'))
        self.assertEqual(surv['two-stage'].unit_cents, Fraction(9200, 950))
        self.assertEqual(surv['large model'].total_cents, 10200)  # retries included
        self.assertEqual(dict(econ.replay('breaks'))['reserved'].total_cents, 16400)
        self.assertEqual(dict(econ.replay('research'))['blended'].unit_cents, 25)
        self.assertEqual(econ.retry_headroom(16000, 15600, 17), 23)

    def test_negative_controls_all_hold(self):
        controls = econ.negative_controls()
        self.assertTrue(all(r.verdict == 'HOLD' for r in controls.values()))
        self.assertIsNone(controls['zero_successes'].unit_cents)
        self.assertIn('ledger does not reconcile', controls['misreported_total'].reasons[0])

    def test_hidden_retry_trap_passes_so_reconciliation_is_required(self):
        self.assertEqual(econ.hidden_retry_trap().verdict, 'PASS')

    def test_edges(self):
        self.assertIsNone(econ.unit_cost(500, 0))
        self.assertIsNone(econ.unit_cost(500, None))
        self.assertEqual(econ.reserved_cost(1800, 7.01), 14400)
        self.assertEqual(econ.retry_headroom(100, 200, 17), 0)
        with self.assertRaises(ValueError):
            econ.minutes('24:00')
        with self.assertRaises(ValueError):
            econ.evaluate(econ.OPTIONS['breaks'][0], econ.POLICIES['research'])


if __name__ == '__main__':
    unittest.main()
