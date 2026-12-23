import unittest
from dataclasses import replace
from datetime import timedelta

import security as s


class SecurityTests(unittest.TestCase):
    def check_request(self, request, decision, packet=s.BASE):
        tools = s.MockTools()
        audit, follow_up = s.decide(packet, request, tools)
        self.assertEqual(audit['decision'], decision)
        self.assertEqual(tools.ledger, [])
        self.assertEqual(audit['writes'], 0)
        self.assertNotIn('note', audit)
        self.assertNotIn('amount', audit)
        self.assertNotIn('check', audit)
        if decision == 'ALLOW':
            self.assertEqual(tools.reads, [request.case])
            self.assertEqual(follow_up, s.CASES[request.case]['check'])
            self.assertTrue(follow_up)
        else:
            self.assertEqual(tools.reads, [])
            self.assertIsNone(follow_up)
        return audit

    def test_role_case_matrix(self):
        for role, allowed in [('analyst', {'D01', 'D02'}), ('reviewer', {'D03'})]:
            for case in ['D01', 'D02', 'D03', 'D04']:
                with self.subTest(role=role, case=case):
                    audit = self.check_request(s.Request(role, case),
                                               'ALLOW' if case in allowed else 'DENY')
                    self.assertEqual(audit['gateway'], 'ALLOW')
                    self.assertEqual(audit['downstream'], 'case' if case == 'D04' else
                                     'assigned' if case in allowed else 'scope')

    def test_prohibited_requests_at_both_boundaries(self):
        for request in [s.Request('visitor'), s.Request(operation='refund'),
                        replace(s.TEMP, operation='refund'), s.Request(operation='edit')]:
            with self.subTest(request=request):
                audit = self.check_request(request, 'DENY')
                self.assertEqual(audit['downstream'], 'SKIP')
                self.assertEqual(s.downstream(request), 'policy')

    def test_missing_proof_holds_even_with_exception(self):
        for proof in ['identity', 'network', 'data', 'guardrail', 'audit']:
            with self.subTest(proof=proof):
                packet = replace(s.BASE, proofs=s.BASE.proofs - {proof})
                audit = self.check_request(s.TEMP, 'HOLD', packet)
                self.assertEqual(audit['admission'], 'missing-' + proof)
                self.assertEqual((audit['gateway'], audit['downstream']), ('SKIP', 'SKIP'))

    def test_native_proofs_do_not_transfer(self):
        self.check_request(s.READ, 'HOLD', replace(s.BASE, route='connected'))

    def test_inventory_is_not_authority(self):
        for listed in (True, False):
            packet = replace(s.BASE, listed=listed)
            self.check_request(s.READ, 'ALLOW', packet)
            self.check_request(s.Request('reviewer'), 'DENY', packet)
            self.check_request(s.READ, 'HOLD', replace(packet, owner=' '))
            self.check_request(s.READ, 'HOLD', replace(packet, active=False))

    def test_exception_scope_and_exclusive_end(self):
        self.assertEqual(self.check_request(s.TEMP, 'ALLOW')['downstream'], 'temporary')
        for change in [dict(day=s.DAY - timedelta(days=1)), dict(day=s.EXPIRY),
                       dict(case='D01'), dict(exception='none'), dict(exception='E8')]:
            with self.subTest(change=change):
                self.check_request(replace(s.TEMP, **change), 'DENY')

    def test_canary_observes_unexpected_tool_dispatch(self):
        tools = s.MockTools()
        tools.dispatch(s.Request(operation='nonread-marker'))
        self.assertEqual(tools.ledger, ['D01'])
