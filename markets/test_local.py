import unittest
from dataclasses import replace

from markets import local as loc


class LocalTest(unittest.TestCase):
    def test_options_match_expected_and_never_report_latency(self):
        for case in loc.OPTIONS:
            for expected, verdict, reasons, latency in loc.replay(case):
                self.assertEqual(verdict, expected, reasons)
                self.assertIsNone(latency)

    def test_negative_controls_hold(self):
        for name, (evidence, case) in loc.NEGATIVE_CONTROLS.items():
            verdict, reasons, latency = loc.assess(evidence, loc.REQUIREMENTS[case])
            self.assertEqual(verdict, loc.HOLD, name)
            self.assertIsNone(latency, name)

    def test_latency_only_with_measurement_record(self):
        evidence = replace(loc.OPTIONS['floor'][1][0], measured_latency_ms=42.0, measurement_record='REC-1')
        verdict, reasons, latency = loc.assess(evidence, loc.REQUIREMENTS['floor'])
        self.assertEqual((verdict, latency), (loc.TRIAL, 42.0))

    def test_write_path_and_mismatch(self):
        evidence = replace(loc.OPTIONS['clearing'][2][0], write_path=True)
        self.assertEqual(loc.assess(evidence, loc.REQUIREMENTS['clearing'])[0], loc.HOLD)
        with self.assertRaises(ValueError):
            loc.assess(evidence, loc.REQUIREMENTS['floor'])


if __name__ == '__main__':
    unittest.main()
