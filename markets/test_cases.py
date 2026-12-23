import re
import unittest
from pathlib import Path

from markets.cases import CAPITAL_MARKETS, TRACKS, for_track

SCENARIOS = Path(__file__).resolve().parent.parent / 'scenarios.js'


class CaseRegisterTest(unittest.TestCase):
    def test_nine_capital_markets_cases_match_browser_clinics(self):
        text = SCENARIOS.read_text(encoding='utf-8')
        found = {k: (t, title) for k, t, title in
                 re.findall(r"^\s*(\w+): \['(\w+)','(Capital markets · [^']+)'", text, re.M)}
        self.assertEqual(found, CAPITAL_MARKETS)
        self.assertEqual(len(CAPITAL_MARKETS), 9)

    def test_fixture_answers_and_figures_agree_with_clinics(self):
        """F32: the notebook fixtures must give the same pass/hold key and figures as the browser clinic."""
        from markets import economics as econ, local as loc, quality as q, security as sec
        text = SCENARIOS.read_text(encoding='utf-8')

        def entry(key):
            # The whole entry: rule, options and the transfer challenge, up to the next case.
            return re.search(r'^\s*' + key + r': \[(.*?)(?=^\s*\w+: \[|^\};)', text, re.S | re.M).group(1)

        def clinic_key(key):
            return [flag == 'true' for flag in re.findall(r"',(true|false),'", entry(key))]

        replayed = {case: [r.verdict == 'PASS' for _, r in econ.replay(case)] for case in econ.OPTIONS}
        replayed |= {case: [row['effect'] == sec.ALLOW for row in sec.replay(case)] for case in sec.OPTIONS}
        replayed |= {case: [v == loc.TRIAL for _, v, _, _ in loc.replay(case)] for case in loc.OPTIONS}
        for case, flags in replayed.items():
            self.assertEqual(flags, clinic_key(case), case)
        facts = {
            'surveillance': ['1,000 existing alerts', '20 labeled', '$0.10', '$92 / 950', '$102 / 980', '$3'],
            'breaks': ['800 unmatched', '16:00', '$160', '$0.17', '$18 per hour', '16:05', '23 retries'],
            'research': ['600 filing', '06:00', '$150', '590', '05:58', '$156', '$138'],
            'actions': ['N2', '3-for-2', '9 May', '200 shares', '200 × 3 / 2 = 300', 'N1'],
            'margin': ['$12m', '$9m', '$1m', '12 − 9 − 1 = 2', '$2.9m', '$13m', 'zero, not a negative'],
            'clearing': ['six parallel', 'four slots'],
        }
        for case, needles in facts.items():
            for needle in needles:
                self.assertIn(needle, entry(case), f'{case}: clinic no longer states {needle!r}')
        self.assertEqual(q._actions(200).expected(), 300)
        self.assertEqual(q._margin(12000, 9000, 1000).expected(), 2000)
        self.assertEqual(q._margin(12000, 13000, 1000).expected(), 0)
        self.assertEqual(loc.REQUIREMENTS['clearing'].slots, 6)
        self.assertEqual(econ.POLICIES['research'].max_total_cents, 15000)
        self.assertEqual(econ.negative_controls()['unproven_window'].total_cents, 13800)

    def test_every_track_has_capital_markets_cases(self):
        self.assertEqual({t: len(for_track(t)) for t in TRACKS},
                         {'economics': 3, 'security': 2, 'quality': 2, 'local': 2})
        with self.assertRaises(ValueError):
            for_track('banking')


if __name__ == '__main__':
    unittest.main()
