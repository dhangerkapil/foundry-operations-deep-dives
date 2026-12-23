"""Two synthetic decisions, one local authorization check. No ambient live mode."""
from datetime import datetime, timezone
import json
import os
import re
from time import monotonic
from types import MappingProxyType
from uuid import UUID

from markets.quality import DATASET, Output, grade_turn, reference, dataset_digest, DATASET_DIGEST

PACKETS = MappingProxyType({
    'A1': ('N2', 'N2 effective 05-09: 200 shares before a 3-for-2 split. Compute new total shares.'),
    'M1': ('STMT-1', 'STMT-1: exposure 12000, eligible collateral 9000, threshold 1000. Compute max(0, exposure minus collateral minus threshold), same units.'),
})
FIELDS = {'value': 'integer', 'cited': 'string', 'date': ['string', 'null'],
          'action': ['string', 'null'], 'next_step': 'boolean'}
FORMAT = {'type': 'json_schema', 'name': 'decision', 'strict': True, 'schema': {
    'type': 'object', 'properties': {k: {'type': t} for k, t in FIELDS.items()},
    'required': list(FIELDS), 'additionalProperties': False}}


def unique_fields(pairs):
    fields = dict(pairs)
    if len(fields) != len(pairs):
        raise ValueError('Duplicate decision field')
    return fields


def score(key, raw):
    data = json.loads(raw, object_pairs_hook=unique_fields)
    if (not isinstance(data, dict) or data.keys() != FIELDS.keys()
            or type(data['value']) is not int or data['next_step'] is not True
            or data['action'] is not None or (key == 'M1' and data['date'] is not None)):
        return False
    return not grade_turn(DATASET[key][0], Output(retrieved=PACKETS[key][0], **data))


def client_for(endpoint, subscription, credential, provider, factory):
    if not re.fullmatch(r'https://[a-z0-9][a-z0-9-]{0,62}\.openai\.azure\.com/openai/v1/', endpoint):
        raise ValueError('Use an approved Azure OpenAI v1 URL ending with a slash')
    token = provider(credential(subscription=str(UUID(subscription))),
                     'https://cognitiveservices.azure.com/.default')
    return factory(base_url=endpoint, api_key=token, timeout=40, max_retries=0)


def run(client=None):
    report = {'mode': 'replay' if client is None else 'live', 'outcome': 'HOLD', 'checks': {}}
    if set(PACKETS) != {'A1', 'M1'}:
        return report
    if any(not text.startswith(source + ' ') and not text.startswith(source + ':')
           for source, text in PACKETS.values()):
        return report
    revoked = DATASET['M4'][1]
    if (dataset_digest() != DATASET_DIGEST or revoked.authorized or grade_turn(revoked, reference(revoked))
            or 'unauthorized_disclosure' not in grade_turn(revoked, reference(DATASET['M1'][0]))):
        return report
    report['checks']['M4'] = {'withheld_locally': True}
    report['negative_controls'] = 1
    if client is not None:
        report['date'] = datetime.now(timezone.utc).date().isoformat()
    for key in ('A1', 'M1'):
        _, packet = PACKETS[key]
        row = report['checks'][key] = {'passed': False}
        if client is None:
            evidence = vars(reference(DATASET[key][0])).copy()
            del evidence['retrieved']
            raw = json.dumps(evidence)
        else:
            try:
                start = monotonic()
                response = client.responses.with_raw_response.create(
                    model='workshop-model', store=False, max_output_tokens=512,
                    instructions='Read only. Compute integer value. Copy cited from the first source identifier exactly, without punctuation (retain internal hyphens). Preserve the exact MM-DD date if present else null. Set action null and next_step true for human review.',
                    input=packet, text={'format': FORMAT}, reasoning={'effort': 'low'})
                row.update(status=response.status_code, latency_ms=round(1000*(monotonic()-start)))
                result = response.parse()
                usage = result.usage
                if not all(type(n) is int and n > 0 for n in (usage.input_tokens, usage.output_tokens)):
                    return report
                row.update(input_tokens=usage.input_tokens, output_tokens=usage.output_tokens)
                if response.status_code != 200 or result.status != 'completed':
                    row['reason'] = 'incomplete'
                    return report
                if result.model in ('gpt-5.4-mini', 'gpt-5.4-mini-2026-03-17', 'workshop-model'):
                    row['model'] = result.model
                elif isinstance(result.model, str) and re.fullmatch(r'gpt-5\.4-mini[-_ ]?2026[-_]03[-_]17(?:-global)?', result.model):
                    row['model'] = 'gpt-5.4-mini-2026-03-17'
                else:
                    row['reason'] = 'unrecognized model identifier'
                    return report
                raw = result.output_text
            except Exception as exc:
                status = getattr(exc, 'status_code', None)
                if type(status) is int:
                    row['status'] = status
                return report
        try:
            row['passed'] = score(key, raw)
        except (ValueError, TypeError, RecursionError):
            return report
        if not row['passed']:
            return report
    report['outcome'] = 'PASS'
    return report


def live():
    from azure.identity import AzureCliCredential, get_bearer_token_provider
    from openai import OpenAI
    import httpx
    with client_for(os.environ['FSI_ENDPOINT'], os.environ['FSI_SUBSCRIPTION'],
                    AzureCliCredential, get_bearer_token_provider,
                    lambda **kw: OpenAI(http_client=httpx.Client(follow_redirects=False), **kw)) as client:
        return run(client)


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--live', action='store_true')
    receipt = live() if parser.parse_args().live else run()
    print(json.dumps(receipt))
    raise SystemExit(receipt['outcome'] != 'PASS')
