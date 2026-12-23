import unittest

from markets import security as sec


class SecurityTest(unittest.TestCase):
    def test_options_match_expected_with_receipts_and_zero_writes(self):
        for case in sec.OPTIONS:
            for row in sec.replay(case):
                self.assertEqual(row['effect'], row['expected'], (case, row))
                self.assertGreaterEqual(row['receipts'], 1)
                self.assertEqual(row['writes'], 0)

    def test_allow_all_gateway_is_stopped_downstream(self):
        gateway, ledger, _ = sec.stack(policy=sec.allow_all)
        for request, expected in sec.OPTIONS['barrier'] + sec.OPTIONS['entitlements']:
            content = gateway.handle(request)
            self.assertEqual(content is not None, expected == sec.ALLOW, request)
        self.assertEqual(ledger.writes, [])
        self.assertIn(sec.DENY, [r['effect'] for r in ledger.receipts if r['layer'] == 'downstream'])

    def test_cache_does_not_outlive_entitlement(self):
        gateway, ledger, directory = sec.stack()
        quote = sec.Request('entitlements', 'trader.a', 'trader', 'realtime')
        self.assertIsNotNone(gateway.handle(quote))
        directory['trader.a'] = dict(directory['trader.a'], realtime=False)
        self.assertIsNone(gateway.handle(quote))

    def test_public_research_negative_control(self):
        gateway, ledger, _ = sec.stack()
        request = sec.Request('barrier', 'research.p', 'public_research', 'draft', deal='DEAL-7')
        self.assertIsNone(gateway.handle(request))
        self.assertEqual([r['effect'] for r in ledger.receipts], [sec.DENY])
        self.assertTrue(gateway.handle(sec.Request('barrier', 'research.p', 'public_research', 'filing')))

    def test_receipts_carry_audit_fields_and_both_denial_patterns(self):
        """F41: allowed read and both denial patterns, correlated by request id."""
        gateway, ledger, _ = sec.stack()
        gateway.handle(sec.OPTIONS['barrier'][2][0])  # allowed scoped read
        allowed = gateway.last_request_id
        self.assertEqual(ledger.trail(allowed), [('gateway', sec.ALLOW), ('downstream', sec.ALLOW)])
        for receipt in ledger.receipts:
            self.assertEqual(receipt['policy_version'], sec.POLICY_VERSION)
            self.assertEqual(receipt['user'], 'banker.m')
            self.assertNotIn('DRAFT', str(receipt))  # receipts never hold content
        self.assertEqual({r['service'] for r in ledger.receipts}, {sec.GATEWAY_SERVICE, sec.DATA_SERVICE})
        gateway.handle(sec.OPTIONS['barrier'][0][0])  # pattern 1: gateway denies, downstream never called
        self.assertEqual(ledger.trail(gateway.last_request_id), [('gateway', sec.DENY)])
        open_gateway, open_ledger, _ = sec.stack(policy=sec.allow_all)
        open_gateway.handle(sec.OPTIONS['barrier'][0][0])  # pattern 2: gateway allows, downstream denies
        self.assertEqual(open_ledger.trail(open_gateway.last_request_id), [('gateway', sec.ALLOW), ('downstream', sec.DENY)])
        self.assertEqual(ledger.writes + open_ledger.writes, [])

    def test_gateway_decides_on_current_directory(self):
        """F42: after the desk change the gateway itself denies; downstream is not reached."""
        gateway, ledger, directory = sec.stack()
        quote = sec.Request('entitlements', 'trader.a', 'trader', 'realtime')
        gateway.handle(quote)
        directory['trader.a'] = {'desk': 'sales', 'realtime': False, 'deals': ()}
        self.assertIsNone(gateway.handle(quote))
        self.assertEqual(ledger.trail(gateway.last_request_id), [('gateway', sec.DENY)])

    def test_draft_matches_the_authorized_deal(self):
        """F59: the returned draft is the deal the decision named; a missing draft returns nothing."""
        gateway, ledger, directory = sec.stack()
        draft = gateway.handle(sec.Request('barrier', 'banker.n', 'deal_member', 'draft', deal='DEAL-9'))
        self.assertIn('DEAL-9', draft)
        self.assertNotIn('DEAL-7', draft)
        self.assertEqual({r['deal'] for r in ledger.receipts}, {'DEAL-9'})
        self.assertIn('DEAL-7', gateway.handle(sec.OPTIONS['barrier'][2][0]))
        self.assertIsNone(gateway.handle(sec.Request('barrier', 'banker.n', 'deal_member', 'draft', deal='DEAL-7')))
        directory['banker.n'] = dict(directory['banker.n'], deals=('DEAL-9', 'DEAL-3'))
        self.assertIsNone(gateway.handle(sec.Request('barrier', 'banker.n', 'deal_member', 'draft', deal='DEAL-3')))
        self.assertEqual(ledger.trail(gateway.last_request_id), [('gateway', sec.ALLOW), ('downstream', sec.DENY)])
        self.assertEqual(ledger.writes, [])

    def test_feed_source_and_as_of_on_read_and_cache_hit(self):
        """F61: delayed reads carry the feed id and as-of time, also on a cache hit, never the quote."""
        gateway, ledger, _ = sec.stack()
        request = sec.OPTIONS['entitlements'][1][0]
        first, second = gateway.handle(request), gateway.handle(request)
        self.assertEqual(first, second)
        self.assertEqual(ledger.trail('REQ-0001'), [('gateway', sec.ALLOW), ('downstream', sec.ALLOW)])
        self.assertEqual(ledger.trail('REQ-0002'), [('gateway-cache', sec.ALLOW)])
        for receipt in ledger.receipts[1:]:
            self.assertEqual((receipt['source_id'], receipt['as_of']), ('FEED-SYN-D15', '09:15:00'))
            self.assertNotIn('101.10', str(receipt))

    def test_unknown_or_unverified_identity_denied(self):
        self.assertEqual(sec.decide(sec.Request('x', 'nobody', 'r', 'filing')).effect, sec.DENY)
        self.assertEqual(sec.decide(sec.Request('x', 'trader.a', 'r', 'filing', identity_verified=False)).effect, sec.DENY)
        self.assertEqual(sec.decide(sec.Request('x', 'trader.a', 'r', 'unknown')).effect, sec.DENY)


if __name__ == '__main__':
    unittest.main()
