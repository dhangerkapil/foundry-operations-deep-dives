import io
import unittest
from contextlib import redirect_stdout
from dataclasses import replace
from unittest.mock import patch

import local


class LocalReplayTests(unittest.TestCase):
    def test_missing_or_ambiguous_case_blocks_placement(self):
        cases = local.load_cases()
        for rows in ([c for c in cases if c['id'] != 'D01'], cases + cases):
            self.assertIn('missing or ambiguous case', local.blockers(local.LAPTOP, rows))

    def test_offline_needs_both_provider_and_cached_model(self):
        self.assertEqual(local.blockers(local.LAPTOP), [])
        self.assertEqual(local.blockers(local.SCENARIOS['cold']), ['cache'])
        self.assertEqual(local.blockers(replace(local.LAPTOP, evidence=local.DEVICE - {'provider'})),
                         ['provider'])

    def test_cloud_pc_is_not_a_physical_laptop_even_when_prepared(self):
        self.assertFalse(local.blockers(replace(local.LAPTOP, network='online')))
        self.assertIn('outside physical-device boundary', local.blockers(local.SCENARIOS['cloud-pc']))

    def test_connected_evidence_cannot_substitute_for_disconnected_staging(self):
        self.assertFalse(local.blockers(local.BRANCH))
        self.assertFalse(local.blockers(local.ISLAND))
        self.assertCountEqual(local.blockers(replace(local.BRANCH, network='disconnected')),
                              ['extension-pack', 'model-pack', 'disconnected-ops', 'local-trust'])
        self.assertEqual(local.blockers(local.SCENARIOS['unstaged']), ['extension-pack'])

    def test_site_load_does_not_mask_missing_controls(self):
        plan = replace(local.BRANCH, demand=4, evidence=local.CONNECTED - {'operator', 'telemetry'})
        self.assertCountEqual(local.blockers(plan), ['capacity', 'operator', 'telemetry'])
        self.assertTrue(local.blockers(replace(plan, demand=3)))
        self.assertTrue(local.blockers(replace(local.BRANCH, demand=0)))

    def test_unknown_paths_never_pass(self):
        for change in ({'host': 'other'}, {'boundary': 'other'}, {'network': 'other'}):
            with self.subTest(change=change):
                self.assertTrue(local.blockers(replace(local.ISLAND, **change)))

    def test_cli_challenge_preserves_uncertainty_and_release_hold(self):
        output = io.StringIO()
        with patch('sys.argv', ['local.py', 'connected', '--omit', 'arc', '--demand', '4']), redirect_stdout(output):
            local.main()
        text = output.getvalue()
        self.assertIn('timing=unmeasured | release=HOLD', text)
        self.assertIn('D02 | disputed=unknown', text)
        self.assertIn('reversal is unconfirmed', text)
        self.assertIn('HOLD: capacity, arc', text)
        self.assertNotIn('FEASIBLE', text)
