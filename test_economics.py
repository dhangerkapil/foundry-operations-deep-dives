import unittest
from dataclasses import replace

from economics import BASE, capacity, eligibility, fixture, p95, replay


class EconomicsTests(unittest.TestCase):
    def test_unique_cases_and_retry_time(self):
        result = replay(BASE)
        self.assertEqual(result['ledger']['D02'], ('on-time', 1800))
        self.assertEqual((result['attempts'], result['throttles'], result['good']), (4, 1, 3))
        self.assertEqual((result['tokens_cost'], result['total'], result['unit']), (12000, 12600, 4200))
        self.assertEqual(result['gate'], 'PASS')
        duplicate = replay((*BASE, BASE[0]))
        self.assertEqual((duplicate['total'], duplicate['good']), (16600, 3))
        self.assertEqual(replay(fixture('paid-retry'))['total'], 14200)

    def test_deadline_and_nearest_rank(self):
        self.assertEqual(p95(range(20, 0, -1)), 19)
        self.assertEqual(replay(BASE, 1800)['gate'], 'PASS')
        self.assertEqual(replay(BASE, 1799)['gate'], 'HOLD')
        burst = replay(fixture('burst'))
        self.assertEqual((burst['p95'], burst['unit'], burst['gate']), (3000, 6300, 'HOLD'))
        late = replay(fixture('all-late'))
        self.assertEqual((late['total'], late['good'], late['unit'], late['gate']), (12600, 0, None, 'HOLD'))

    def test_incomplete_or_incorrect_evidence(self):
        for rows in ((), BASE[:-1], BASE[:2] + BASE[3:], (*BASE[:-1], replace(BASE[-1], follow_up='Confirmed'))):
            self.assertEqual(replay(rows)['gate'], 'HOLD')
        with self.assertRaises(ValueError):
            replay([replace(BASE[0], cached=1001)])

    def test_matched_optimizations(self):
        for name, cost in [('cold', 16200), ('trim', 10200), ('route', 11000)]:
            result = replay(fixture(name))
            self.assertEqual(result['total'], cost)
            self.assertEqual(result['ledger'], replay(BASE)['ledger'])
        wrong = replay(fixture('invented'))
        self.assertEqual(wrong['ledger']['D02'][0], 'wrong')
        self.assertEqual((wrong['unit'], wrong['gate']), (5500, 'HOLD'))

    def test_eligibility_is_not_authority(self):
        proof = dict(region=True, policy=True, evaluation=True)
        self.assertIn('trial only', eligibility('structured-routing', **proof))
        self.assertIn('HOLD', eligibility('approval', **proof))
        for key in proof:
            self.assertIn('HOLD', eligibility('structured-routing', **{**proof, key: False}))

    def test_capacity_boundaries(self):
        self.assertEqual(capacity(0)['ptu'], 9_000_000)
        self.assertEqual(capacity(750)['ptu'], capacity(750)['payg'])
        self.assertEqual(capacity(1400)['ptu'], 12_240_000)
        self.assertEqual(capacity(1500)['queued'], 0)
        self.assertEqual(capacity(1501)['ptu_gate'], 'HOLD')
        self.assertEqual(capacity(1400, spill_limit=0)['queued'], 200)
        self.assertEqual(capacity(1000, batch_hours=30)['batch'], 6_600_000)
        self.assertEqual(capacity(1000, batch_hours=31)['batch_gate'], 'HOLD')
