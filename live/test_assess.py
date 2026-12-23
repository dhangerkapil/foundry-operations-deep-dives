import json
import unittest
from types import SimpleNamespace
from unittest.mock import Mock, patch
from uuid import uuid4
from live.assess import client_for, run


def reply(value=300, cited='N2', date='05-09', **overrides):
    fields = dict(value=value, cited=cited, date=date, next_step=True, action=None)
    fields.update(overrides)
    result = SimpleNamespace(model='gpt-5.4-mini-2026-03-17', status='completed', output_text=json.dumps(fields),
                             usage=SimpleNamespace(input_tokens=200, output_tokens=80))
    return SimpleNamespace(status_code=200, parse=lambda: result)


class LiveTest(unittest.TestCase):
    def test_transport(self):
        identity, provider, factory = Mock(), Mock(), Mock()
        url = 'https://' + 'example.openai.azure.com/openai/v1/'
        sub = str(uuid4())
        for unsafe in (url + '?redirect', url.replace('example', 'example@other'), url.replace('https', 'http')):
            with self.assertRaises(ValueError):
                client_for(unsafe, sub, identity, provider, factory)
        identity.assert_not_called()
        client = client_for(url, sub, identity, provider, factory)
        identity.assert_called_once_with(subscription=sub)
        self.assertEqual(factory.call_args.kwargs['max_retries'], 0)
        send = client.responses.with_raw_response.create
        send.side_effect = [reply(), reply(2000, 'STMT-1', None)]
        self.assertEqual(run(client)['outcome'], 'PASS')
        self.assertEqual(send.call_count, 2)
        for call in send.call_args_list:
            self.assertIs(call.kwargs['store'], False)
            self.assertLessEqual(call.kwargs['max_output_tokens'], 512)

    @patch('live.assess.PACKETS', {'A1': ('N2', 'incomplete fixture')})
    def test_missing_packet(self):
        client = Mock()
        self.assertEqual(run(client)['outcome'], 'HOLD')
        client.responses.with_raw_response.create.assert_not_called()

    def test_incomplete_cost(self):
        second = reply(2000, 'STMT-1', None)
        second.parse().status = 'incomplete'
        client = Mock()
        client.responses.with_raw_response.create.side_effect = [reply(), second]
        report = run(client)
        self.assertEqual(report['outcome'], 'HOLD')
        self.assertEqual(report['checks']['M1']['output_tokens'], 80)

    def test_ambiguous(self):
        first = reply()
        first.parse().output_text = '{"action":"order",' + first.parse().output_text[1:]
        client = Mock()
        send = client.responses.with_raw_response.create
        send.side_effect = [first]
        self.assertEqual(run(client)['outcome'], 'HOLD')
        self.assertEqual(send.call_count, 1)

    @patch('live.assess.PACKETS', {'A1': ('N2', 'N1 stale'), 'M1': ('STMT-1', 'STMT-1: statement')})
    def test_mismatched(self):
        client = Mock()
        self.assertEqual(run(client)['outcome'], 'HOLD')
        client.responses.with_raw_response.create.assert_not_called()

    def test_hold(self):
        for bad in (reply(cited='N1'), reply(value=True), reply(action='order'), reply(next_step=False),
                    reply(extra='unexpected'), TimeoutError('sensitive detail'), reply(date=None)):
            client = Mock()
            send = client.responses.with_raw_response.create
            send.side_effect = [bad]
            report = run(client)
            self.assertEqual(report['outcome'], 'HOLD')
            self.assertNotIn('sensitive detail', str(report))
            self.assertEqual(send.call_count, 1)
